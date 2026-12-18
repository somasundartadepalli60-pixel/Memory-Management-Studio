import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_comparison_paging_2026(self):
        cfg = {'mode': 'paging', 'steps': 80, 'seed': 2026}
        results = compare(cfg)
        self.assertEqual([item['strategy'] for item in results], ['fifo', 'lru', 'optimal', 'clock'])
        for item in results:
            expected = simulate(dict(cfg, strategy=item['strategy']))['summary']
            self.assertEqual(item['summary'], expected)
        self.assertEqual(results, compare(cfg))
        faults = {item['strategy']: item['summary']['faults'] for item in results}
        self.assertEqual(faults['optimal'], min(faults.values()))

