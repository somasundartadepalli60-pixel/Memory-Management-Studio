import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_2(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [0]}, 2: {'refs': [2]}}
        self.assertEqual(reachable(graph, {0}), set(range(2)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {2}), {2})
        self.assertEqual(reachable(graph, {3}), set())

