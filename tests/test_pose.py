import math
import random
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "examples")]
from demo import H, TRUTH, W  # noqa: E402
from pose.draw import to_svg  # noqa: E402
from pose.heatmap import decode, gaussian  # noqa: E402
from pose.metrics import SIGMAS, oks, pck  # noqa: E402
from pose.skeleton import BONES, INDEX, NAMES, Point, angle, joint_angles  # noqa: E402
from pose.smooth import OneEuro  # noqa: E402


class Skeleton(unittest.TestCase):
    def test_layout(self):
        self.assertEqual((len(NAMES), len(set(NAMES)), len(SIGMAS)), (17, 17, 17))
        self.assertTrue(all(0 <= i < 17 for b in BONES for i in b))

    def test_angles(self):
        o = Point(0, 0)
        for deg in (0, 30, 90, 135, 180):
            r = math.radians(deg)
            self.assertAlmostEqual(angle(Point(2, 0), o, Point(math.cos(r), math.sin(r))), deg, places=6)
        self.assertIsNone(angle(o, o, Point(1, 0)))

    def test_hidden_joint_has_no_angle(self):
        pose = list(TRUTH)
        pose[INDEX["왼손목"]] = Point(0, 0, 0.1)
        self.assertNotIn("왼팔꿈치", joint_angles(pose))
        self.assertIn("오른팔꿈치", joint_angles(pose))


class Heatmap(unittest.TestCase):
    def test_finds_position_between_cells(self):
        rng = random.Random(0)
        for _ in range(50):
            x, y = rng.uniform(3, 28), rng.uniform(3, 20)
            p = decode(gaussian(32, 24, x, y))
            self.assertLess(math.dist(p[:2], (x, y)), 1e-6)

    def test_stride_and_edges(self):
        p = decode(gaussian(16, 16, 5, 7), stride=4)
        self.assertAlmostEqual(p.x, 20)
        self.assertAlmostEqual(p.y, 28)
        self.assertEqual(decode([[1.0, 0.0], [0.0, 0.0]])[:2], (0, 0))
        self.assertEqual(decode([[0.0] * 3 for _ in range(3)]).score, 0)


class Metrics(unittest.TestCase):
    def test_perfect_and_worse(self):
        area = W * H
        off = lambda d: [Point(p.x + d, p.y) for p in TRUTH]
        self.assertEqual(oks(TRUTH, TRUTH, area), 1)
        self.assertEqual(pck(TRUTH, TRUTH), 1)
        self.assertGreater(oks(off(3), TRUTH, area), oks(off(12), TRUTH, area))
        self.assertEqual(pck(off(500), TRUTH), 0)

    def test_unmarked_joint_is_skipped(self):
        truth, pred = list(TRUTH), list(TRUTH)
        truth[0], pred[0] = Point(0, 0, 0), Point(999, 999)
        self.assertEqual(oks(pred, truth, 1000), 1)


class Smooth(unittest.TestCase):
    def test_less_jitter(self):
        rng, f = random.Random(1), OneEuro()
        raw = [100 + rng.gauss(0, 2) for _ in range(300)]
        out = [f(i / 30, x) for i, x in enumerate(raw)]
        move = lambda v: sum(abs(b - a) for a, b in zip(v[30:], v[31:]))
        self.assertLess(move(out), move(raw) * 0.5)

    def test_follows_and_rejects_backward_time(self):
        f = OneEuro()
        for i in range(200):
            y = f(i / 30, 0 if i < 50 else 100)
        self.assertAlmostEqual(y, 100, places=1)
        with self.assertRaises(ValueError):
            f(0, 1)


class Draw(unittest.TestCase):
    def test_svg_hides_uncertain_joints(self):
        pose = list(TRUTH)
        pose[INDEX["오른발목"]] = Point(1, 1, 0)
        root = ET.fromstring(to_svg(pose, W, H))
        count = lambda tag: len(root.findall("{http://www.w3.org/2000/svg}" + tag))
        self.assertEqual((count("circle"), count("line")), (16, len(BONES) - 1))


if __name__ == "__main__":
    unittest.main()
