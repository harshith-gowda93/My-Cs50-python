import os
class Year():
    def __init__ (self,year):
        self.year =year
        self.doctors = {}
    def add_doctor (self,doc_name,doctor):
        if doc_name not in self.doctors:
            self.doctors[doc_name]=doctor
            return True
        else:
            print("Doctor Already exists")
            return False
    def save(self, doc_name,filename=None):
        ...
    @classmethod
    def load (self,doc_name=None,filename=None):
        pkl_files= [f for f in os.listdir('.')if f.endswith(".pkl")]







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
    def __init__(self,month_name,l_shift=0,s_shift=0):
        self.month_name= month_name
        self.l_shift = l_shift
        self.s_shift = s_shift
        self.total_hours = 0
        self.total_tds_deducted = 0
        self.gross_earnings = 0
        self.tds_deducted_earnings = 0
        self.total_hours= 0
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

    def __str__(self):
        return self.month_name
