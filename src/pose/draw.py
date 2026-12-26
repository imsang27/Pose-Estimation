"""자세를 SVG 그림으로 그린다. 왼쪽과 오른쪽을 색으로 구분한다."""
from __future__ import annotations
from .skeleton import BONES, NAMES, Point

LEFT, RIGHT, MIDDLE = "#ff9f1c", "#2ec4b6", "#f4f1de"


def _color(*names: str) -> str:
    if all(n.startswith("왼") for n in names):
        return LEFT
    return RIGHT if all(n.startswith("오른") for n in names) else MIDDLE


def to_svg(pose: list[Point], width: int, height: int, min_score: float = 0.3) -> str:
    seen = [p.score >= min_score for p in pose]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="사람 골격">',
           f'<rect width="{width}" height="{height}" fill="#1d2b3a"/>']
    for a, b in BONES:
        if seen[a] and seen[b]:
            p, q = pose[a], pose[b]
            out.append(f'<line x1="{p.x:.1f}" y1="{p.y:.1f}" x2="{q.x:.1f}" y2="{q.y:.1f}" '
                       f'stroke="{_color(NAMES[a], NAMES[b])}" stroke-width="5" stroke-linecap="round"/>')
    for p, name, ok in zip(pose, NAMES, seen):
        if ok:
            out.append(f'<circle cx="{p.x:.1f}" cy="{p.y:.1f}" r="5" fill="{_color(name)}" stroke="#1d2b3a" '
                       f'stroke-width="2"><title>{name} {p.score:.2f}</title></circle>')
    return "\n".join(out + ["</svg>"]) + "\n"
