import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_4(self):
        blocks = [{'start': 4, 'size': 8}, {'start': 20, 'size': 4}]
        s = memory_stats(blocks, 32)
        self.assertEqual(s['used'], 12)
        self.assertEqual(s['free'], 20)
        self.assertEqual(s['largest_hole'], 8)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 32), [(0, 4), (12, 8), (24, 8)])

