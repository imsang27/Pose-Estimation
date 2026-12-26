"""히트맵을 만들고, 히트맵에서 관절 위치를 읽는다."""
from __future__ import annotations
import math
from .skeleton import Point

Map = list[list[float]]


def gaussian(width: int, height: int, x: float, y: float, sigma: float = 2.0) -> Map:
    """(x, y)에서 가장 높고 멀어질수록 낮아지는 정답 히트맵."""
    return [[math.exp(-((c - x) ** 2 + (r - y) ** 2) / (2 * sigma * sigma)) for c in range(width)]
            for r in range(height)]


def _offset(left: float, mid: float, right: float) -> float:
    """세 칸의 로그 값에 포물선을 맞춰 꼭대기가 칸 중심에서 얼마나 벗어났는지 구한다."""
    if min(left, mid, right) <= 0:
        return 0.0
    a, b, c = math.log(left), math.log(mid), math.log(right)
    curve = a - 2 * b + c
    return max(-0.5, min(0.5, (a - c) / (2 * curve))) if curve < 0 else 0.0


def decode(heat: Map, stride: float = 1.0) -> Point:
    """가장 높은 칸을 찾고 이웃 칸으로 칸보다 작은 위치까지 다듬는다.

    stride는 히트맵 한 칸이 원본 사진에서 차지하는 픽셀 수다.
    """
    h, w = len(heat), len(heat[0])
    r, c = max(((r, c) for r in range(h) for c in range(w)), key=lambda p: heat[p[0]][p[1]])
    dx = _offset(heat[r][c - 1], heat[r][c], heat[r][c + 1]) if 0 < c < w - 1 else 0.0
    dy = _offset(heat[r - 1][c], heat[r][c], heat[r + 1][c]) if 0 < r < h - 1 else 0.0
    return Point((c + dx) * stride, (r + dy) * stride, heat[r][c])
