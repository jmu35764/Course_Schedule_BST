import unittest
import csv
from schedule_item import ScheduleItem
from schedule import Schedule
from search_trees import BSTMap, AVLTreeMap

class TestSchedule(unittest.TestCase):

    def test_empty_tree(self):
        tree = BSTMap()
        self.assertEqual(tree.height(), -1)

    def test_single_node(self):
        tree = BSTMap()
        tree.insert(1,1)
        self.assertEqual(tree.height(), 0)

    def test_tree_heights(self):
        bst_tree = BSTMap()
        bst_tree.insert(1, 10)
        bst_tree.insert(2, 20)
        bst_tree.insert(3, 30)
        self.assertEqual(bst_tree.height(),2)