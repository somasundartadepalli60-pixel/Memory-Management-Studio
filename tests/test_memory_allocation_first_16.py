import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_allocation_first_16(self):
        r = simulate({'mode': 'allocation', 'strategy': 'first', 'capacity': 16, 'max_size': 1, 'release': 0, 'steps': 200})
        s = r['summary']
        self.assertEqual(s['allocated'], 16)
        self.assertEqual(s['failed'], 184)
        self.assertEqual(s['released'], 0)
        self.assertEqual(s['used'], 16)
        self.assertEqual(s['free'], 0)
        self.assertEqual(s['fragmentation'], 0)
        self.assertEqual(len(r['events']), 200)

