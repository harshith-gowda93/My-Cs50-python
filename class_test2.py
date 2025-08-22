import os
import pickle
import datetime
import calendar
class Year():
    def __init__ (self,year):
        self.year =year
        self.doctors = {}
    def create_doc (self,doc_name,doc_specialization):
        doc_obj=Doctor(doc_name,doc_specialization)
        self.add_doctor (doc_obj.name,doc_obj)

    def add_doctor (self,doc_name,doctor):
        if doc_name not in self.doctors:
            self.doctors[doc_name]=doctor
            return True
        else:
            print("Doctor Already exists")
            return False
    def save(self,filename=None):
        if filename:
            with open (filename,'wb') as file:
                print (os.getcwd())
                pickle.dump(self,file)
    @classmethod
    def load (self,filename=None):
        pkl_files= [f for f in os.listdir('/workspaces/153889839/project')if f.endswith(".pkl")]

        if filename in pkl_files:
            with open (filename,'rb') as file:
                return pickle.load(file)
        elif filename not in pkl_files:
            print("Error file not found")


class Doctor():
    def __init__ (self,name,specialization):
        self.doc_name= name
        self.doc_specialization= specialization
        self.hospitals={}
        self.salary = 0
    def add_hospital(self, hospital_name,hospital):
        if hospital_name not in self.hospitals:
            self.hospital[hospital_name] = hospital
        else:
            return(f"{hospital_name} already exists")
    def delete_hospital(self, hospital_name):
        if hospital_name in self.hospitals:
            del self.hospitals[hospital_name]
    def add_fixed_salary(self,salary):
        self.salary= salary

    def __str__(self):
        return self.doc_name

class Hospital ():
    def __init__(self,name,rate):
        self.name = name
        self.rate = rate
        self.tds_percent = 0
        self.months={}
    def tds_percentage(self,tds):
        self.tds_percent = float(tds/100)
    def add_month(self,month_name,month):
        if month_name not in self.months:
            self.months[month_name]= month
        else:
            return (f"Hospital: {month_name} Already Exists")
    def tds_of_month(self,month_name):
        if month_name in self.months:
            return self.months[month_name].total_tds_deducted

    def delete_month(self,month_name):
        if month_name in self.months:
            del self.months[month_name]
    def __str__(self):
        return self.name

class Month():
    def __init__(self,year,month_name,l_shift=0,s_shift=0):
        self.month_year = (year,month_name)
        self.month_name= month_name
        self.l_shift = l_shift
        self.s_shift = s_shift
        self.total_hours = 0
        self.total_tds_deducted = 0
        self.gross_earnings = 0
        self.tds_deducted_earnings = 0
        self.total_hours= 0
        self.shifts=[]
    def calculate_tds_deducted_earnings(self,rate,tds=None):
        self.total_hours= (self.l_shift*12)+(self.s_shift*6)
        self.gross_earnings = self.total_hours *rate
        if tds:
            tds_amount = self.gross_earnings *tds
            self.total_tds_deducted= tds_amount
            self.tds_deducted_earnings = self.gross_earnings-tds_amount
    def log_l_shift(self):
        self.l_shift+=1
    def log_s_shift(self):
        self.s_shift+=1
    @property
    def month_year(self):
        return self
    @month_year.setter
    def month_year(self,year_month):
        year,month_name = year_month
        if month_name in ['January','February','March']:
            self._month_year = year+1
        else:
            self._month_year = year

    def __str__(self):
        return self.month_name

class Shift():
    def __init__ (self,date,start_time,shift_duration,month):
        self._month = month
        self.month_name=month.month_name
        self.shift_start_datetime = datetime.datetime(month.month_year,self.month_name,date,start_time)
        self.shift_duration =datetime.timedelta(hours=shift_duration)
        self.end_time = start_time+shift_duration
        self._month.shifts= self

    def __str__(self):
        return(f'Shift Details\nShift Date:{self.shift_start_datetime.date()}\nShift Duration:{self.shift_duration}hrs\nShift Start:{self.shift_Start_datetime.hour}\nShift End:{self.end_time}')
