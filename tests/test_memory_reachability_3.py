import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_3(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [2]}, 2: {'refs': [0]}, 3: {'refs': [3]}}
        self.assertEqual(reachable(graph, {0}), set(range(3)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {3}), {3})
        self.assertEqual(reachable(graph, {4}), set())

