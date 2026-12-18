import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_validation_allocation_steps_below_minimum(self):
        with self.assertRaises(ValueError):
            config({'mode': 'allocation', 'steps': 0})

