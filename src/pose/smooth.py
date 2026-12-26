"""영상에서 관절이 떨리는 것을 줄이는 One Euro 필터.

천천히 움직이면 많이 다듬고, 빠르게 움직이면 덜 다듬어 늦게 따라오는 것을 줄인다.
"""
from __future__ import annotations
import math


class OneEuro:
    def __init__(self, min_cutoff: float = 1.0, beta: float = 0.02, d_cutoff: float = 1.0):
        self.min_cutoff, self.beta, self.d_cutoff = min_cutoff, beta, d_cutoff
        self.t = self.x = None
        self.dx = 0.0

    @staticmethod
    def _alpha(cutoff: float, dt: float) -> float:
        r = 2 * math.pi * cutoff * dt
        return r / (r + 1)

    def __call__(self, t: float, x: float) -> float:
        """t초에 잰 값 x를 다듬어 돌려준다."""
        if self.t is None:
            self.t, self.x = t, x
            return x
        dt = t - self.t
        if dt <= 0:
            raise ValueError("시간은 앞으로만 가야 합니다.")
        a = self._alpha(self.d_cutoff, dt)
        self.dx = a * (x - self.x) / dt + (1 - a) * self.dx
        a = self._alpha(self.min_cutoff + self.beta * abs(self.dx), dt)
        self.t, self.x = t, a * x + (1 - a) * self.x
        return self.x
