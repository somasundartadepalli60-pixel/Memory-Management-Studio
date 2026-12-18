import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_1(self):
        blocks = [{'id': 1, 'start': 1, 'size': 1}, {'id': 2, 'start': 4, 'size': 2}]
        moved = pack(blocks)
        self.assertEqual(moved, 3)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 1)
        self.assertEqual(holes(blocks, 8), [(3, 5)])
        self.assertEqual(memory_stats(blocks, 8)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

