import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_optimal_2(self):
        r = simulate({'mode': 'paging', 'strategy': 'optimal', 'frames': 2, 'pages': 2, 'trace': [0, 1, 0, 1, 0, 1, 0, 1], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 2)
        self.assertEqual(s['hits'], 6)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

