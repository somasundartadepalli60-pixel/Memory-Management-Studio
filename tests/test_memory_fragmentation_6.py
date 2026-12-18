import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_6(self):
        blocks = [{'start': 6, 'size': 12}, {'start': 30, 'size': 6}]
        s = memory_stats(blocks, 48)
        self.assertEqual(s['used'], 18)
        self.assertEqual(s['free'], 30)
        self.assertEqual(s['largest_hole'], 12)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 48), [(0, 6), (18, 12), (36, 12)])

