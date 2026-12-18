import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_1(self):
        blocks = [{'start': 1, 'size': 2}, {'start': 5, 'size': 1}]
        s = memory_stats(blocks, 8)
        self.assertEqual(s['used'], 3)
        self.assertEqual(s['free'], 5)
        self.assertEqual(s['largest_hole'], 2)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 8), [(0, 1), (3, 2), (6, 2)])

