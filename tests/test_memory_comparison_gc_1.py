import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_comparison_gc_1(self):
        cfg = {'mode': 'gc', 'steps': 80, 'seed': 1}
        results = compare(cfg)
        self.assertEqual([item['strategy'] for item in results], ['sweep', 'compact', 'generational'])
        for item in results:
            expected = simulate(dict(cfg, strategy=item['strategy']))['summary']
            self.assertEqual(item['summary'], expected)
        self.assertEqual(results, compare(cfg))

