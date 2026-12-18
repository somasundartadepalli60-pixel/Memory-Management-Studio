import unittest
from engine import simulate, config, compare, holes, pack, reachable, memory_stats


class MemoryRegression(unittest.TestCase):
    def test_compaction_18(self):
        blocks = [{'id': 1, 'start': 18, 'size': 18}, {'id': 2, 'start': 72, 'size': 36}]
        moved = pack(blocks)
        self.assertEqual(moved, 54)
        self.assertEqual(blocks[0]['start'], 0)
        self.assertEqual(blocks[1]['start'], 18)
        self.assertEqual(holes(blocks, 144), [(54, 90)])
        self.assertEqual(memory_stats(blocks, 144)['fragmentation'], 0)
        self.assertEqual(pack(blocks), 0)

