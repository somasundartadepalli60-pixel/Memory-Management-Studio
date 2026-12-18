import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_3(self):
        blocks = [{'start': 3, 'size': 6}, {'start': 15, 'size': 3}]
        s = memory_stats(blocks, 24)
        self.assertEqual(s['used'], 9)
        self.assertEqual(s['free'], 15)
        self.assertEqual(s['largest_hole'], 6)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 24), [(0, 3), (9, 6), (18, 6)])

