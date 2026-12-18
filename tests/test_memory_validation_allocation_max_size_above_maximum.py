import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_validation_allocation_max_size_above_maximum(self):
        with self.assertRaises(ValueError):
            config({'mode': 'allocation', 'max_size': 513})

