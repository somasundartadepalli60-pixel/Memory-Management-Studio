import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_2(self):
        blocks = [{'start': 2, 'size': 4}, {'start': 10, 'size': 2}]
        s = memory_stats(blocks, 16)
        self.assertEqual(s['used'], 6)
        self.assertEqual(s['free'], 10)
        self.assertEqual(s['largest_hole'], 4)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 16), [(0, 2), (6, 4), (12, 4)])

