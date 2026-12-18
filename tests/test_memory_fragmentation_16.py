import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_fragmentation_16(self):
        blocks = [{'start': 16, 'size': 32}, {'start': 80, 'size': 16}]
        s = memory_stats(blocks, 128)
        self.assertEqual(s['used'], 48)
        self.assertEqual(s['free'], 80)
        self.assertEqual(s['largest_hole'], 32)
        self.assertEqual(s['fragmentation'], 60.0)
        self.assertEqual(holes(blocks, 128), [(0, 16), (48, 32), (96, 32)])

