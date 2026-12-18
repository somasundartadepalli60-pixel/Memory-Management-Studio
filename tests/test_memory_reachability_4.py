import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_4(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [2]}, 2: {'refs': [3]}, 3: {'refs': [0]}, 4: {'refs': [4]}}
        self.assertEqual(reachable(graph, {0}), set(range(4)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {4}), {4})
        self.assertEqual(reachable(graph, {5}), set())

