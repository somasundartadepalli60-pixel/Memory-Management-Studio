import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_optimal_1(self):
        r = simulate({'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 1, 'trace': [0, 0, 0, 0], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 1)
        self.assertEqual(s['hits'], 3)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

