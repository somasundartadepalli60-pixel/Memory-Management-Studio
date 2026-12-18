import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_allocation_worst_8(self):
        r = simulate({'mode': 'allocation', 'strategy': 'worst', 'capacity': 8, 'max_size': 1, 'release': 0, 'steps': 200})
        s = r['summary']
        self.assertEqual(s['allocated'], 8)
        self.assertEqual(s['failed'], 192)
        self.assertEqual(s['released'], 0)
        self.assertEqual(s['used'], 8)
        self.assertEqual(s['free'], 0)
        self.assertEqual(s['fragmentation'], 0)
        self.assertEqual(len(r['events']), 200)

