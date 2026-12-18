import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_10(self):
        blocks = [{'start': 10, 'size': 20}, {'start': 50, 'size': 10}]
        s = memory_stats(blocks, 80)
        self.assertEqual(s['used'], 30)
        self.assertEqual(s['free'], 50)
        self.assertEqual(s['largest_hole'], 20)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 80), [(0, 10), (30, 20), (60, 20)])

