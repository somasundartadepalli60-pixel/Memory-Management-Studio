import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_3(self):
        blocks = [{'id': 1, 'start': 3, 'size': 3}, {'id': 2, 'start': 12, 'size': 6}]
        moved = pack(blocks)
        self.assertEqual(moved, 9)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 3)
        self.assertEqual(holes(blocks, 24), [(9, 15)])
        self.assertEqual(memory_stats(blocks, 24)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

