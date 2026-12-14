import csv
from schedule_item import ScheduleItem
from schedule import Schedule

def main():
    schedule = Schedule()
    schedule.load_csv("courses_2023.csv")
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
                    for _, item in schedule._private.inorder_items():
                        item.format_row()

                    print(schedule._private.height())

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
                    #comb_course = schedule.search_courses("", "", "")
                    #print(comb_course)
                    emp_list = []
                    subject = input("Subject: ").strip().upper()
                    catalog = input("Catalog: ").strip()
                    section = input("Section: ").strip().upper()

                    emp_list = [item.format_row() for _, item in schedule._private.inorder_items()
                        if (subject == "" or item.subject == subject)
                        and (catalog == "" or item.catalog == catalog)
                        and (section == "" or item.section == section)]

                    if emp_list == []:
                        print("Invalid Entry")

                case 4:
                    #return schedule.search_instructor()
                    #instr_course = schedule.search_instructor()
                    #print(instr_course)
                    instructor = input("Instructor last name: ").strip().casefold()

                    for _, item in schedule._private.inorder_items():
                        if (instructor == "" or item.Instructor.split(",", 1)[0].strip().casefold()
                            == instructor):
                            item.format_row()

                case 5:
                    #return schedule.search_courses_and_instr("","","","")
                    #field_instr = schedule.search_courses_and_instr("","","","")
                    #print(field_instr)
                    subject = input("Subject: ").strip().upper()
                    catalog = input("Catalog: ").strip()
                    section = input("Section: ").strip().upper()
                    instructor = input("Instructor last name: ").strip().casefold()

                    for _, item in schedule._private.inorder_items():
                        if ((subject == "" or item.subject == subject)
                        and (catalog == "" or item.catalog == catalog)
                        and (section == "" or item.section == section)
                        and (instructor == "" or item.Instructor.split(",", 1)[0].strip().casefold() == instructor)):
                            item.format_row()

                case 0:
                    return print("Exiting....")


if __name__ == "__main__":
    main()