import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_2(self):
        blocks = [{'id': 1, 'start': 2, 'size': 2}, {'id': 2, 'start': 8, 'size': 4}]
        moved = pack(blocks)
        self.assertEqual(moved, 6)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 2)
        self.assertEqual(holes(blocks, 16), [(6, 10)])
        self.assertEqual(memory_stats(blocks, 16)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

