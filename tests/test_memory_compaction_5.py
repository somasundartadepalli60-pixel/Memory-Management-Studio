import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_5(self):
        blocks = [{'id': 1, 'start': 5, 'size': 5}, {'id': 2, 'start': 20, 'size': 10}]
        moved = pack(blocks)
        self.assertEqual(moved, 15)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 5)
        self.assertEqual(holes(blocks, 40), [(15, 25)])
        self.assertEqual(memory_stats(blocks, 40)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

