import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_13(self):
        blocks = [{'start': 13, 'size': 26}, {'start': 65, 'size': 13}]
        s = memory_stats(blocks, 104)
        self.assertEqual(s['used'], 39)
        self.assertEqual(s['free'], 65)
        self.assertEqual(s['largest_hole'], 26)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 104), [(0, 13), (39, 26), (78, 26)])

