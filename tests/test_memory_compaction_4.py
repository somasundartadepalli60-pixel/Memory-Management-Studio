import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_4(self):
        blocks = [{'id': 1, 'start': 4, 'size': 4}, {'id': 2, 'start': 16, 'size': 8}]
        moved = pack(blocks)
        self.assertEqual(moved, 12)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 4)
        self.assertEqual(holes(blocks, 32), [(12, 20)])
        self.assertEqual(memory_stats(blocks, 32)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

