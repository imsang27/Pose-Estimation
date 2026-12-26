"""관절 17개(COCO 순서)와 뼈대, 관절 각도."""
from __future__ import annotations
import math
from typing import NamedTuple


class Point(NamedTuple):
    x: float
    y: float
    score: float = 1.0


NAMES = ("코", "왼눈", "오른눈", "왼귀", "오른귀", "왼어깨", "오른어깨", "왼팔꿈치", "오른팔꿈치",
         "왼손목", "오른손목", "왼엉덩이", "오른엉덩이", "왼무릎", "오른무릎", "왼발목", "오른발목")
INDEX = {n: i for i, n in enumerate(NAMES)}

BONES = tuple((INDEX[a], INDEX[b]) for a, b in (
    ("코", "왼눈"), ("코", "오른눈"), ("왼눈", "왼귀"), ("오른눈", "오른귀"),
    ("왼어깨", "오른어깨"), ("왼어깨", "왼팔꿈치"), ("왼팔꿈치", "왼손목"),
    ("오른어깨", "오른팔꿈치"), ("오른팔꿈치", "오른손목"),
    ("왼어깨", "왼엉덩이"), ("오른어깨", "오른엉덩이"), ("왼엉덩이", "오른엉덩이"),
    ("왼엉덩이", "왼무릎"), ("왼무릎", "왼발목"), ("오른엉덩이", "오른무릎"), ("오른무릎", "오른발목")))

# 각도 이름: (한쪽 끝, 꼭짓점, 다른 쪽 끝)
ANGLES = {f"{s}{j}": tuple(INDEX[s + p] for p in t) for s in ("왼", "오른") for j, t in {
    "팔꿈치": ("어깨", "팔꿈치", "손목"), "어깨": ("팔꿈치", "어깨", "엉덩이"),
    "엉덩이": ("어깨", "엉덩이", "무릎"), "무릎": ("엉덩이", "무릎", "발목")}.items()}


def angle(a: Point, b: Point, c: Point) -> float | None:
    """꼭짓점 b에서 벌어진 각도(0~180도). 두 점이 겹치면 정할 수 없어 None."""
    ux, uy, vx, vy = a.x - b.x, a.y - b.y, c.x - b.x, c.y - b.y
    if (ux == uy == 0) or (vx == vy == 0):
        return None
    return math.degrees(math.atan2(abs(ux * vy - uy * vx), ux * vx + uy * vy))


def joint_angles(pose: list[Point], min_score: float = 0.3) -> dict[str, float]:
    """잘 보이는 관절로만 각도를 구한다."""
    out = {}
    for name, ids in ANGLES.items():
        pts = [pose[i] for i in ids]
        value = angle(*pts) if min(p.score for p in pts) >= min_score else None
        if value is not None:
            out[name] = value
    return out
