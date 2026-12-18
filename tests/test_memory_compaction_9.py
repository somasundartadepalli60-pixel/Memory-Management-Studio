import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_9(self):
        blocks = [{'id': 1, 'start': 9, 'size': 9}, {'id': 2, 'start': 36, 'size': 18}]
        moved = pack(blocks)
        self.assertEqual(moved, 27)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 9)
        self.assertEqual(holes(blocks, 72), [(27, 45)])
        self.assertEqual(memory_stats(blocks, 72)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

