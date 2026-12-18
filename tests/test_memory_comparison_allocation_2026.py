import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_comparison_allocation_2026(self):
        cfg = {'mode': 'allocation', 'steps': 80, 'seed': 2026}
        results = compare(cfg)
        self.assertEqual([item['strategy'] for item in results], ['first', 'best', 'worst', 'next'])
        for item in results:
            expected = simulate(dict(cfg, strategy=item['strategy']))['summary']
            self.assertEqual(item['summary'], expected)
        self.assertEqual(results, compare(cfg))

