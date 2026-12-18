import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_7(self):
        blocks = [{'start': 7, 'size': 14}, {'start': 35, 'size': 7}]
        s = memory_stats(blocks, 56)
        self.assertEqual(s['used'], 21)
        self.assertEqual(s['free'], 35)
        self.assertEqual(s['largest_hole'], 14)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 56), [(0, 7), (21, 14), (42, 14)])

