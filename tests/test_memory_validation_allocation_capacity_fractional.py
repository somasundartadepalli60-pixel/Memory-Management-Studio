import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_validation_allocation_capacity_fractional(self):
        with self.assertRaises(ValueError):
            config({'mode': 'allocation', 'capacity': 1.5})

