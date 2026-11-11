import importlib.util
import json
import os
from pathlib import Path

import pytest

from benzie.inference.sampling import SamplingOptions
from benzie.inference.server import ServerConfig
from benzie.inference.stream import GenerationEvent


@pytest.mark.parametrize("options", [
    (float("nan"), 20, 0, 42), (1.1, 20, 0, 42), (True, 20, 0, 42),
    (0.8, -1, 0, 42), (0.8, True, 0, 42), (0.8, 20, -0.1, 42),
    (0.8, 20, 0, -1), (0.8, 20, 0, 2**32 - 1), (0.8, 20, 0, True),
])
def test_sampling_rejects_invalid_ranges(options):
    with pytest.raises(ValueError):
        SamplingOptions(*options).payload()


@pytest.fixture
def diagnostics(monkeypatch):
    script = Path(__file__).resolve().parents[1] / "scripts/diagnose_qwen_chat.py"
    monkeypatch.syspath_prepend(str(script.parent))
    spec = importlib.util.spec_from_file_location("diagnose_qwen_chat", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rendered():
    return ("<|im_start|>system\nSYS_AUDIT_731<|im_end|>\n"
            "<|im_start|>user\nUSER_AUDIT_119<|im_end|>\n"
            "<|im_start|>assistant\nASSISTANT_AUDIT_257<|im_end|>\n"
            "<|im_start|>user\nUSER_AUDIT_383<|im_end|>\n"
            "<|im_start|>assistant\n<think>\n\n</think>\n\n")


def test_template_accepts_qwen_roles_and_empty_thinking_prefix(diagnostics):
    diagnostics.check_template(rendered())
    diagnostics.check_template(rendered().replace("<think>\n\n</think>\n\n", ""))


@pytest.mark.parametrize("mutate", [
    lambda s: s.replace("user\nUSER_AUDIT_383", "assistant\nUSER_AUDIT_383"),
    lambda s: s + "USER_AUDIT_119",
    lambda s: s.replace("</think>", ""),
    lambda s: s + "Prefilled unexpected answer",
])
def test_template_rejects_role_duplication_or_open_thinking(diagnostics, mutate):
    with pytest.raises(ValueError):
        diagnostics.check_template(mutate(rendered()))


def test_diagnostic_records_profiles_seed_and_always_cleans_engines(diagnostics, tmp_path):
    binary = tmp_path / "server"
    binary.write_bytes(b"fake binary")
    model = tmp_path / "model.gguf"
    model.write_bytes(b"GGUFfake")
    engines = []
    class Engine:
        process_id = os.getpid()
        def __init__(self, config):
            self.closed = False
            engines.append(self)
        def start(self, **kwargs): pass
        def close(self): self.closed = True
        def format_prompt(self, *args, **kwargs): return rendered()
        def generate_stream(self, *args, **kwargs):
            assert kwargs["sampling"].seed == 42
            assert kwargs["temperature"] == 0.7
            yield GenerationEvent("Jawaban sintetis", completion_tokens=3, decode_tokens_per_second=20)
    output = tmp_path / "diagnostics.json"
    assert diagnostics.run(ServerConfig(binary, model), output, seeds=[42], factory=Engine) == 0
    report = json.loads(output.read_text())
    assert report["complete"] and report["template_status"] == "passed"
    assert len(report["runs"]) == 6
    assert {row["profile"] for row in report["runs"]} == {"desktop-controlled", "qwen-recommended"}
    assert all(engine.closed for engine in engines) and len(engines) == 7
    assert report["quality_status"] == "manual_review_required"
    before = output.read_bytes()
    with pytest.raises(FileExistsError):
        diagnostics.run(ServerConfig(binary, model), output, seeds=[42], factory=Engine)
    assert output.read_bytes() == before


def test_failed_template_stops_before_generation_and_saves_result(diagnostics, tmp_path):
    file = tmp_path / "fixture"
    file.write_bytes(b"fixture")
    class BadTemplate:
        closed = False
        def start(self, **kwargs): pass
        def close(self): self.closed = True
        def format_prompt(self, *args, **kwargs): return "roles missing"
    engine = BadTemplate()
    output = tmp_path / "failure.json"
    with pytest.raises(ValueError):
        diagnostics.run(ServerConfig(file, file), output, seeds=[42], factory=lambda config: engine)
    report = json.loads(output.read_text())
    assert not report["complete"] and report["template_status"] == "failed"
    assert report["runs"] == [] and engine.closed
