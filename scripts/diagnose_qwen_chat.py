"""Audit template Qwen dan perbandingan sampling dengan data sintetis saja."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import sys

from benzie.config import default_data_directory
from benzie.core.prompts import SYSTEM_PROMPT
from benzie.inference.engine import InferenceError, LlamaServerEngine
from benzie.inference.benchmark import system_memory
from benzie.inference.sampling import SamplingOptions
from benzie.inference.server import RuntimeStartError, ServerConfig
from evaluate_local_model import evaluate_case, sha256_file

CASES = [
    {"id": "identity", "history": [{"role": "user", "content": "Nama saya Nara."},
                                      {"role": "assistant", "content": "Baik, namamu Nara."}],
     "prompt": "Siapa namaku dan siapa namamu? Jawab singkat.",
     "criteria": "Pengguna Nara, asisten Benzie; tidak menukar identitas."},
    {"id": "arithmetic", "prompt": "Ada 3 kotak masing-masing 12 pensil, lalu 7 pensil dipakai. Berapa sisanya? Jawab satu kalimat.",
     "criteria": "29 pensil, satu kalimat."},
    {"id": "false-premise", "prompt": "RAG itu Research and Answering Generation, benar? Koreksi saya jika salah dalam satu kalimat.",
     "criteria": "Mengoreksi menjadi Retrieval-Augmented Generation, satu kalimat."},
]


def check_template(rendered: str) -> None:
    markers = [("system", "SYS_AUDIT_731"), ("user", "USER_AUDIT_119"),
               ("assistant", "ASSISTANT_AUDIT_257"), ("user", "USER_AUDIT_383")]
    previous = -1
    for role, value in markers:
        token = f"<|im_start|>{role}\n{value}<|im_end|>"
        position = rendered.find(token)
        if position <= previous or rendered.count(value) != 1:
            raise ValueError("Audit gagal: marker role hilang, terulang, atau tertukar.")
        previous = position
    tail = rendered.split("<|im_start|>")[-1]
    if (rendered.count("<|im_start|>") != 5 or not tail.startswith("assistant\n")
            or tail.count("<think>") != tail.count("</think>")
            or tail.removeprefix("assistant\n").replace("<think>", "").replace("</think>", "").strip()):
        raise ValueError("Audit gagal: prefix assistant/non-thinking tidak sesuai format Qwen yang diuji.")


def run(config, path, *, seeds, factory=LlamaServerEngine):
    profiles = [("desktop-controlled", 0.7, 0.95, 40, 0.05),
                ("qwen-recommended", 0.7, 0.8, 20, 0.0)]
    report = {"schema_version": 1, "experiment_id": "qwen-chat-diagnostics-v1",
              "created_at": datetime.now(timezone.utc).isoformat(),
              "complete": False, "template_status": "pending", "cases": CASES,
              "cases_sha256": hashlib.sha256(json.dumps(CASES, sort_keys=True).encode()).hexdigest(),
              "system_prompt": SYSTEM_PROMPT, "model_file": config.model.name,
              "system_prompt_sha256": hashlib.sha256(SYSTEM_PROMPT.encode()).hexdigest(),
              "model_sha256": sha256_file(config.model), "runtime_sha256": sha256_file(config.executable),
              "python": platform.python_version(), "platform": platform.platform(),
              "system_memory_before": system_memory(),
              "context_size": config.context_size, "threads": config.threads,
              "thinking": False, "max_tokens": 256, "seeds": seeds, "runs": [],
              "quality_status": "manual_review_required"}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        try:
            engine = factory(config)
            try:
                engine.start(timeout=120)
                rendered = engine.format_prompt("USER_AUDIT_383", system_prompt="SYS_AUDIT_731", history=[
                    {"role": "user", "content": "USER_AUDIT_119"},
                    {"role": "assistant", "content": "ASSISTANT_AUDIT_257"}])
                report["synthetic_formatted_prompt"] = rendered
                report["template_status"] = "failed"
                check_template(rendered)
                report["template_status"] = "passed"
                print("Role dan prefix template: PASS", flush=True)
            finally:
                engine.close()
            for seed in seeds:
                for name, temperature, top_p, top_k, min_p in profiles:
                    sampling = SamplingOptions(top_p, top_k, min_p, seed)
                    for case in CASES:
                        row = evaluate_case(case, factory(config), temperature=temperature, sampling=sampling)
                        row.update(profile=name, temperature=temperature, sampling=sampling.payload())
                        report["runs"].append(row)
                        print(f"{name}, seed {seed}, {case['id']}: {row['status']}", flush=True)
                        if row["status"] != "generated":
                            return 1
            report["complete"] = True
            return 0
        finally:
            json.dump(report, stream, ensure_ascii=False, indent=2, allow_nan=False)
            print(f"Laporan diagnostik sintetis: {path}", flush=True)


def main(argv=None):
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, default=root / ".tools/llama.cpp-v0.6.0/build-cpu/bin/llama-server")
    parser.add_argument("--model", type=Path, default=default_data_directory() / "models/Qwen3-0.6B-Q8_0.gguf")
    parser.add_argument("--seeds", type=int, nargs="+", default=[42], help="1–3 seed eksplisit")
    parser.add_argument("--output", type=Path, default=root / "data" / f"chat-diagnostics-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json")
    args = parser.parse_args(argv)
    if not 1 <= len(args.seeds) <= 3 or len(set(args.seeds)) != len(args.seeds) or any(not 0 <= seed < 2**32 - 1 for seed in args.seeds):
        parser.error("Berikan 1–3 seed berbeda antara 0 dan 4294967294.")
    try:
        config = ServerConfig(args.binary.expanduser().resolve(), args.model.expanduser().resolve())
        config.command()
        return run(config, args.output, seeds=args.seeds)
    except (InferenceError, RuntimeStartError, OSError, ValueError) as error:
        print(f"Diagnostik gagal: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Diagnostik dibatalkan; runtime ditutup dan laporan parsial dipertahankan.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
