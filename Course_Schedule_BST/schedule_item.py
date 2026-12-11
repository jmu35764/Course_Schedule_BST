from dataclasses import dataclass
import csv

@dataclass(frozen=True)
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    TotEnrl: int
    CapEnrl: int
    Instructor: str


    #item = ScheduleItem()
    def get_key(self):
        key = (self.subject, self.catalog, self.section)
        return key

    def format_row(self):
        #Print  the row based on the keys that were inserted, only value with key, not key itself
        return print(f"Subject:{self.subject:<4} Catalog:{self.catalog:<4} Section:{self.section:<5}" 
        f" Component: {self.component:<4} Session: {self.session:<4} Units: {self.units:<4}"
        f"Total Enrollment: {self.TotEnrl:<3} Cap Enrollment: {self.CapEnrl:<3} Instructor: {self.Instructor:<25}")



    #create @claassmethod
    #def from csv_row(cls, row:dict) -> "ScheduleItem"
