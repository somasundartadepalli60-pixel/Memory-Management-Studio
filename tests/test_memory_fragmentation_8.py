import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_8(self):
        blocks = [{'start': 8, 'size': 16}, {'start': 40, 'size': 8}]
        s = memory_stats(blocks, 64)
        self.assertEqual(s['used'], 24)
        self.assertEqual(s['free'], 40)
        self.assertEqual(s['largest_hole'], 16)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 64), [(0, 8), (24, 16), (48, 16)])

