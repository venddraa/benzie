"""Parameter sampling eksplisit opsional; profil model tidak di-hardcode ke core."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class SamplingOptions:
    top_p: float
    top_k: int
    min_p: float
    seed: int

    def payload(self) -> dict:
        for name, value in (("top_p", self.top_p), ("min_p", self.min_p)):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
                raise ValueError(f"{name} harus berada pada rentang 0–1.")
        if type(self.top_k) is not int or self.top_k < 0:
            raise ValueError("top_k harus integer non-negatif.")
        if type(self.seed) is not int or not 0 <= self.seed < 2**32 - 1:
            raise ValueError("Seed eksplisit harus integer 0–4294967294.")
        return {"top_p": self.top_p, "top_k": self.top_k, "min_p": self.min_p, "seed": self.seed}
