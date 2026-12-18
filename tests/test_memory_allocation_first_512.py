import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_allocation_first_512(self):
        r = simulate({'mode': 'allocation', 'strategy': 'first', 'capacity': 512, 'max_size': 1, 'release': 0, 'steps': 200})
        s = r['summary']
        self.assertEqual(s['allocated'], 200)
        self.assertEqual(s['failed'], 0)
        self.assertEqual(s['released'], 0)
        self.assertEqual(s['used'], 200)
        self.assertEqual(s['free'], 312)
        self.assertEqual(s['fragmentation'], 0)
        self.assertEqual(len(r['events']), 200)

