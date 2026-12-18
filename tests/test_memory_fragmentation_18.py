import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_18(self):
        blocks = [{'start': 18, 'size': 36}, {'start': 90, 'size': 18}]
        s = memory_stats(blocks, 144)
        self.assertEqual(s['used'], 54)
        self.assertEqual(s['free'], 90)
        self.assertEqual(s['largest_hole'], 36)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 144), [(0, 18), (54, 36), (108, 36)])

