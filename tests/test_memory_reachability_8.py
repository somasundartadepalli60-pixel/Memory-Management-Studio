import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_8(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [2]}, 2: {'refs': [3]}, 3: {'refs': [4]}, 4: {'refs': [5]}, 5: {'refs': [6]}, 6: {'refs': [7]}, 7: {'refs': [0]}, 8: {'refs': [8]}}
        self.assertEqual(reachable(graph, {0}), set(range(8)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {8}), {8})
        self.assertEqual(reachable(graph, {9}), set())

