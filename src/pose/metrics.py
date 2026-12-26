"""추정한 자세가 정답과 얼마나 가까운지 잰다."""
from __future__ import annotations
import math
from .skeleton import INDEX, Point

# COCO 평가에서 쓰는 관절별 허용 폭. 눈은 좁고 엉덩이는 넓다.
SIGMAS = (.026, .025, .025, .035, .035, .079, .079, .072, .072, .062, .062, .107, .107, .087, .087, .089, .089)


def oks(pred: list[Point], truth: list[Point], area: float) -> float:
    """관절 유사도(0~1). 정답의 score가 0인 관절은 표시되지 않은 것으로 보고 뺀다."""
    if area <= 0:
        raise ValueError("area는 0보다 커야 합니다.")
    total = [math.exp(-((p.x - t.x) ** 2 + (p.y - t.y) ** 2) / (2 * area * (2 * s) ** 2))
             for p, t, s in zip(pred, truth, SIGMAS, strict=True) if t.score > 0]
    return sum(total) / len(total) if total else 0.0


def pck(pred: list[Point], truth: list[Point], ratio: float = 0.2) -> float:
    """몸통 길이의 ratio 안에 들어온 관절의 비율."""
    a, b = truth[INDEX["왼어깨"]], truth[INDEX["오른엉덩이"]]
    limit = math.dist(a[:2], b[:2]) * ratio
    hits = [math.dist(p[:2], t[:2]) <= limit for p, t in zip(pred, truth, strict=True) if t.score > 0]
    return sum(hits) / len(hits) if hits else 0.0
