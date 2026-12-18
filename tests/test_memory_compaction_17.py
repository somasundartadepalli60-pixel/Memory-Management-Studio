import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_17(self):
        blocks = [{'id': 1, 'start': 17, 'size': 17}, {'id': 2, 'start': 68, 'size': 34}]
        moved = pack(blocks)
        self.assertEqual(moved, 51)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 17)
        self.assertEqual(holes(blocks, 136), [(51, 85)])
        self.assertEqual(memory_stats(blocks, 136)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

