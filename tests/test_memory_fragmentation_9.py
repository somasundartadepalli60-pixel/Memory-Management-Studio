import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_9(self):
        blocks = [{'start': 9, 'size': 18}, {'start': 45, 'size': 9}]
        s = memory_stats(blocks, 72)
        self.assertEqual(s['used'], 27)
        self.assertEqual(s['free'], 45)
        self.assertEqual(s['largest_hole'], 18)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 72), [(0, 9), (27, 18), (54, 18)])

