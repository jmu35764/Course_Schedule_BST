#from csv import DictReader
import csv
from schedule_item import ScheduleItem
from search_trees import BSTMap, AVLTreeMap

class Schedule:

    def __init__(self, tree = 0):
        #self.reader = {}
        self._private = self.select_tree(tree)
    
    def select_tree(self, tree):
        #tree = 0
        if tree == 0:
            while (tree != 1 or tree != 2):
                print("Select Tree type")
                print("1. BST")
                print("2. AVL")
                tree = int(input())

                if tree == 1:
                    #print("B map selected")
                    return BSTMap()
                elif tree == 2:
                    return AVLTreeMap()
                else:
                    print("Invlid Entry")

        elif tree == 1:
            return BSTMap()
        
        elif tree == 2:
            return AVLTreeMap()

        else:
            tree == 0




    def add_entry(self, key, item):
        self._private[key] = item
        
    
    def load_csv(self, path):
        file_handle = open(path, "r", newline = "", encoding = "utf-8-sig")
        reader = csv.DictReader(file_handle)
        for row in reader:
            item = ScheduleItem(
                subject=row["Subject"].strip(),
                catalog=row["Catalog"].strip(),
                section=row["Section"].strip(),
                component=row["Component"],
                session=row["Session"],
                units=int(row["Units"]),
                TotEnrl=int(row["TotEnrl"]),
                CapEnrl=int(row["CapEnrl"]),
                Instructor=row["Instructor"].strip()
                )
            key = item.get_key()
            self._private.insert(key, item)
            #self.add_entry(key,item)
            #item.format_row()


    def get_spef_section(self, key):
        return self._private[key].format_row()

    #@classmethod
    def search_courses(self, subject = "", catalog = "", section = ""):
        #schedule = cls
        if subject == "":
            subject = input("Subject: ").strip().upper()
        else:
            subject = subject.strip().upper()

        if catalog == "":
            catalog = input("Catalog: ").strip()
        else:
            catalog = catalog.strip()

        if section == "":
            section = input("Section: ").strip().upper()
        else:
            section = section.strip().upper()

        emp_list = []
    
        emp_list = [item.format_row() for item in self._private.values()
            if (subject == "" or item.subject == subject)
            and (catalog == "" or item.catalog == catalog)
            and (section == "" or item.section == section)]

        if len(emp_list) == 0:
            try:
                raise ValueError("Invalid Entry")
            except ValueError as e:
                return print("Error: ", e)

        else:
            return emp_list
                       

    def search_instructor(self):
        instructor = input("Instructor last name: ").strip().casefold()

        return [item.format_row() for item in self._private.values()
                   if item.Instructor.split(",", 1)[0].strip().casefold()
                    == instructor]

    def search_courses_and_instr(self, subject = "", catalog = "", section = "", instructor = ""):
        #schedule = cls
        if subject == "":
            subject = input("Subject: ").strip().upper()
        else:
            subject = subject.strip().upper()

        if catalog == "":
            catalog = input("Catalog: ").strip()
        else:
            catalog = catalog.strip()

        if section == "":
            section = input("Section: ").strip().upper()
        else:
            section = section.strip().upper()

        if instructor == "":
            instructor = input("Instructor last name: ").strip().casefold()
        else:
            instructor = instructor.strip().casefold()

        emp_list = []
    
        emp_list = [item.format_row() for item in self._private.values()
            if (subject == "" or item.subject == subject)
            and (catalog == "" or item.catalog == catalog)
            and (section == "" or item.section == section)
            and (instructor == "" or item.Instructor.split(",", 1)[0].strip().casefold() == instructor)]

        if len(emp_list) == 0:
            try:
                raise ValueError("Invalid Entry")
            except ValueError as e:
                return print("Error: ", e)

        else:
            return emp_list

if __name__ == "__main__":
    test_01 = Schedule()
    #test_01.load_csv("courses.csv")
    test_01.load_csv("courses_2023.csv")

    #CODE FOR LISTING A SINGLE ITEM BASED ON KEY
    a_class = test_01._private.search(("AIR","154","01HL" ))
    a_class.format_row()
    #print(list(test_01._private.inorder_items()))

    #CODE FOR LISTING ALL ITEMS IN ORDER
    for _, item in test_01._private.inorder_items():
        item.format_row()
    
    #CODE FOR LISTING ITEMS THAT ARE FILTERED
    test_03 = Schedule()
    test_03.load_csv("courses_2023.csv")
    subject = input("Subject: ").strip().upper()
    catalog = input("Catalog: ").strip()
    section = input("Section: ").strip().upper()
    instructor = input("Instructor last name: ").strip().casefold()

    for _, item in test_03._private.inorder_items():
        if ((subject == "" or item.subject == subject)
            and (catalog == "" or item.catalog == catalog)
            and (section == "" or item.section == section)
            and (instructor == "" or item.Instructor.split(",", 1)[0].strip().casefold() == instructor)):
            item.format_row()
    
    # print(test_01._private.height())
    # test_02 = Schedule()
    # print(test_02._private.height())
    #bio_class.format_row()



    #allbio = test_01.search_courses("bio", "", "")
    #candin = test_01.search_courses_and_instr("bio", "", "", "Hardage")
    #bob = test_01.search_courses("BOB", None, None)
    #print(bob)
    #allcsc = test_01.search_courses("BIO", None, None)
    #test_01.search_instructor()
    #for item in allbio:
    #    item.format_row()
    #for each Schedule

