import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_11(self):
        blocks = [{'start': 11, 'size': 22}, {'start': 55, 'size': 11}]
        s = memory_stats(blocks, 88)
        self.assertEqual(s['used'], 33)
        self.assertEqual(s['free'], 55)
        self.assertEqual(s['largest_hole'], 22)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 88), [(0, 11), (33, 22), (66, 22)])

