import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_paging_fit_fifo_3(self):
        r = simulate({'mode': 'paging', 'strategy': 'fifo', 'frames': 3, 'pages': 3, 'trace': [0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2], 'write': 0})
        s = r['summary']
        self.assertEqual(s['faults'], 3)
        self.assertEqual(s['hits'], 9)
        self.assertEqual(s['evictions'], 0)
        self.assertEqual(s['writebacks'], 0)
        self.assertEqual(s['hit_rate'], 75.0)

