import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_5(self):
        blocks = [{'start': 5, 'size': 10}, {'start': 25, 'size': 5}]
        s = memory_stats(blocks, 40)
        self.assertEqual(s['used'], 15)
        self.assertEqual(s['free'], 25)
        self.assertEqual(s['largest_hole'], 10)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 40), [(0, 5), (15, 10), (30, 10)])

