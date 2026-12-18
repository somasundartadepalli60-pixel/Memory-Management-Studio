import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_reachability_16(self):
        graph = {0: {'refs': [1]}, 1: {'refs': [2]}, 2: {'refs': [3]}, 3: {'refs': [4]}, 4: {'refs': [5]}, 5: {'refs': [6]}, 6: {'refs': [7]}, 7: {'refs': [8]}, 8: {'refs': [9]}, 9: {'refs': [10]}, 10: {'refs': [11]}, 11: {'refs': [12]}, 12: {'refs': [13]}, 13: {'refs': [14]}, 14: {'refs': [15]}, 15: {'refs': [0]}, 16: {'refs': [16]}}
        self.assertEqual(reachable(graph, {0}), set(range(16)))
        self.assertEqual(reachable(graph, set()), set())
        self.assertEqual(reachable(graph, {16}), {16})
        self.assertEqual(reachable(graph, {17}), set())

