import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_writeback_optimal_2(self):
        r = simulate({'mode': 'paging', 'strategy': 'optimal', 'frames': 1, 'pages': 2, 'trace': [0, 1], 'write': 100})
        s = r['summary']
        self.assertEqual(s['faults'], 2)
        self.assertEqual(s['hits'], 0)
        self.assertEqual(s['evictions'], 1)
        self.assertEqual(s['writebacks'], 1)
        self.assertTrue(all(e['dirty_victim'] for e in r['events'][1:]))

