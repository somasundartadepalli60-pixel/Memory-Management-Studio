import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_validation_allocation_release_null(self):
        with self.assertRaises(ValueError):
            config({'mode': 'allocation', 'release': None})

