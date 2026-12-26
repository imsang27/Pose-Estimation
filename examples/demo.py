"""가짜 히트맵으로 전체 흐름을 보여 준다. 사진을 읽는 모델은 아직 없다.

python examples/demo.py [저장할 파일.svg]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from pose.draw import to_svg  # noqa: E402
from pose.heatmap import decode, gaussian  # noqa: E402
from pose.metrics import oks, pck  # noqa: E402
from pose.skeleton import Point, joint_angles  # noqa: E402

W, H, STRIDE = 256, 320, 4
# 한 팔을 들고 선 사람. 화면의 왼쪽이 그 사람의 오른쪽이다.
TRUTH = [Point(x, y) for x, y in (
    (128, 50), (135, 43), (121, 43), (145, 48), (111, 48), (158, 92), (98, 92), (187, 62), (80, 134),
    (201, 22), (74, 173), (148, 178), (108, 178), (154, 236), (100, 235), (158, 294), (84, 291))]


def main() -> None:
    maps = [gaussian(W // STRIDE, H // STRIDE, p.x / STRIDE, p.y / STRIDE) for p in TRUTH]
    pose = [decode(m, STRIDE) for m in maps]
    print(f"정답과의 유사도 OKS {oks(pose, TRUTH, 110 * 275):.4f}, PCK {pck(pose, TRUTH):.0%}")
    for name, deg in joint_angles(pose).items():
        print(f"  {name} {deg:.0f}도")
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "examples" / "demo.svg"
    out.write_text(to_svg(pose, W, H), encoding="utf-8")
    print("그림:", out)


if __name__ == "__main__":
    main()
