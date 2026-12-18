import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_5(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [2]}, 2: {'refs': [3]}, 3: {'refs': [4]}, 4: {'refs': [0]}, 5: {'refs': [5]}}
        self.assertEqual(reachable(graph, {0}), set(range(5)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {5}), {5})
        self.assertEqual(reachable(graph, {6}), set())

