import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_17(self):
        blocks = [{'start': 17, 'size': 34}, {'start': 85, 'size': 17}]
        s = memory_stats(blocks, 136)
        self.assertEqual(s['used'], 51)
        self.assertEqual(s['free'], 85)
        self.assertEqual(s['largest_hole'], 34)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 136), [(0, 17), (51, 34), (102, 34)])

