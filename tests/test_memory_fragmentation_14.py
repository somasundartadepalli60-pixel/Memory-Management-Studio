import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_14(self):
        blocks = [{'start': 14, 'size': 28}, {'start': 70, 'size': 14}]
        s = memory_stats(blocks, 112)
        self.assertEqual(s['used'], 42)
        self.assertEqual(s['free'], 70)
        self.assertEqual(s['largest_hole'], 28)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 112), [(0, 14), (42, 28), (84, 28)])

