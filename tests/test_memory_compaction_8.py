import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_8(self):
        blocks = [{'id': 1, 'start': 8, 'size': 8}, {'id': 2, 'start': 32, 'size': 16}]
        moved = pack(blocks)
        self.assertEqual(moved, 24)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 8)
        self.assertEqual(holes(blocks, 64), [(24, 40)])
        self.assertEqual(memory_stats(blocks, 64)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

