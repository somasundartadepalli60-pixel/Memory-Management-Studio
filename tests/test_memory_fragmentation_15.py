import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_15(self):
        blocks = [{'start': 15, 'size': 30}, {'start': 75, 'size': 15}]
        s = memory_stats(blocks, 120)
        self.assertEqual(s['used'], 45)
        self.assertEqual(s['free'], 75)
        self.assertEqual(s['largest_hole'], 30)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 120), [(0, 15), (45, 30), (90, 30)])

