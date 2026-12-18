import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_12(self):
        blocks = [{'start': 12, 'size': 24}, {'start': 60, 'size': 12}]
        s = memory_stats(blocks, 96)
        self.assertEqual(s['used'], 36)
        self.assertEqual(s['free'], 60)
        self.assertEqual(s['largest_hole'], 24)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 96), [(0, 12), (36, 24), (72, 24)])

