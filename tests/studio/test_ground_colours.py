"""Ground-type colours as the engine reads map_ground_types.tga.

These are the engine's own colours, the same in M2EX and REX. From December 2026 this file held low fertility, high
fertility and sparse forest swapped round, taken from one mod's table. Don't change
them to match a mod: the engine reads every mod with these.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from twit.studio.game.vocab import GROUND, GROUND_TYPES  # noqa: E402


class GroundColours(unittest.TestCase):
    def test_engine_legend(self):
        expected = {
            "fertility_low": (0, 128, 128),
            "fertility_medium": (96, 160, 64),
            "fertility_high": (101, 124, 0),
            "wilderness": (0, 0, 0),
            "hills": (128, 128, 64),
            "mountains_low": (98, 65, 65),
            "mountains_high": (196, 128, 128),
            "forest_sparse": (0, 128, 0),
            "forest_dense": (0, 64, 0),
            "swamp": (0, 255, 128),
            "beach": (255, 255, 255),
            "sea_shallow": (196, 0, 0),
            "sea_deep": (128, 0, 0),
            "ocean": (64, 0, 0),
            "impassable_land": (64, 64, 64),
            "impassable_sea": (0, 0, 64),
        }
        self.assertEqual({code: s.rgb for code, s in GROUND.items()}, expected)

    def test_colours_are_distinct(self):
        colours = [s.rgb for s in GROUND_TYPES]
        self.assertEqual(len(colours), len(set(colours)))


if __name__ == "__main__":
    unittest.main()
