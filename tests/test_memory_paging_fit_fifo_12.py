import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_fifo_12(self):
        r = simulate({'mode': 'paging', 'strategy': 'fifo', 'frames': 12, 'pages': 12, 'trace': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 12)
        self.assertEqual(s['hits'], 36)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

