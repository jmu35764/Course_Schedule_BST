import csv
from schedule_item import ScheduleItem
from schedule import Schedule

def main():
    schedule = Schedule()
    schedule.load_csv("courses.csv")
    entry = 1

    while(entry !=0):
        print("\nCOURSE SCHEDULE SYSTEM")
        print("1. Display the full schedule")
        print("2. Find a course section by full key")
        print("3. Search by any combination of key fields")
        print("4. Search by instructor surname")
        print("5. Search by key fields AND instructor surname")
        print("0. Exit")

        entry = int(input())

    #if isinstance(entry, int)
        if (entry >= 0) or (entry <= 5):
            match entry:
                case 1:
                    for _, item in test_01._private.inorder_items():
                        item.format_row()

                case 2:
                    subject = input("Subject: ").strip().upper()
                    catalog = input("Catalog: ").strip()
                    section = input("Section: ").strip().upper()
                    key = (subject, catalog, section)
                    #course = schedule.get_spef_section(key)
                    course = schedule._private.search(key)
                    course.format_row()
                    #print(course)
                
                case 3:
                    #return schedule.search_courses("", "", "")
                    comb_course = schedule.search_courses("", "", "")
                    #print(comb_course)

                case 4:
                    #return schedule.search_instructor()
                    instr_course = schedule.search_instructor()
                    #print(instr_course)

                case 5:
                    #return schedule.search_courses_and_instr("","","","")
                    field_instr = schedule.search_courses_and_instr("","","","")
                    #print(field_instr)

                case 0:
                    return print("Exiting....")


if __name__ == "__main__":
    main()