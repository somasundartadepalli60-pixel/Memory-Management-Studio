import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_14(self):
        blocks = [{'id': 1, 'start': 14, 'size': 14}, {'id': 2, 'start': 56, 'size': 28}]
        moved = pack(blocks)
        self.assertEqual(moved, 42)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 14)
        self.assertEqual(holes(blocks, 112), [(42, 70)])
        self.assertEqual(memory_stats(blocks, 112)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

