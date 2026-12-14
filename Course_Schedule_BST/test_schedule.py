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
        avl_tree = AVLTreeMap()
        avl_tree.insert(1, 10)
        avl_tree.insert(2, 20)
        avl_tree.insert(3, 30)
        self.assertEqual(avl_tree.height(),1)

    def test_search_and_replace(self):
        bst_tree = BSTMap()
        bst_tree.insert(4, 13)
        bst_tree.insert(19, 6)
        self.assertEqual(bst_tree.search(4),13)
        self.assertEqual(bst_tree.search(19),6)
        bst_tree.insert(4, 16)
        bst_tree.insert(19,1)
        self.assertEqual(bst_tree.search(4),16)
        self.assertEqual(bst_tree.search(19),1)

    def test_missing_key(self):
        bst_tree = BSTMap()
        bst_tree.insert(1, 10)
        bst_tree.insert(2, 20)
        bst_tree.insert(3, 30)
        self.assertEqual(bst_tree.search(4),None)

    def test_unmatched_filter(self):
        bst_tree = BSTMap()
        bst_tree.insert({1,1}, 10)
        bst_tree.insert({1,2}, 20)
        bst_tree.insert({1,3}, 30)

        emp_list = [item for _, item in bst_tree.inorder_items() if (item == 40)]
        self.assertEqual(emp_list,[])

    def test_BST_AVL_same(self):
        bst_sched = Schedule(1)
        bst_sched.load_csv("courses_2023.csv")
        avl_sched = Schedule(2)
        avl_sched.load_csv("courses_2023.csv")

        bst_list = [item.format_row() for _, item in bst_sched._private.inorder_items()]
        avl_list = [item.format_row() for _, item in avl_sched._private.inorder_items()]
        self.assertEqual(bst_list, avl_list)

        key = ("AIR", "154", "01HL")
        bst_course = bst_sched._private.search(bst_key)
        avl_course = avl_sched._private.search(avl_key)
        self.assertEqual(bst_course, avl_course)