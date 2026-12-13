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
        tree = BTSMap()
        tree.insert(1,1)
        self.assertEqual(tree.height(), 0)

