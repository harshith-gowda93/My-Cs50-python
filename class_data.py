import calendar
import datetime

class Doctor():
    def __init__(self,name,field,fixed_salary=None,year=None):
        self.name = name
        self.field = field
        self.fixed_salary = fixed_salary
        self.assessment_year = year
    def add_fixed_salary(self,fixed_salary):
        self.fixed_salary = fixed_salary

    def add_year(self,year):
        self.assessment_year=year
    def __str__(self):
        return f'Name:{self.name}\nSpecialization:{self.field}\nAssessment Year: {self.assessment_year}'


class Assessment_Year ():
    def __init__(self,year):
        self.assessment_year= year
        self.months={}
    def add_month(self,month,month_name):
        self.months[month_name] = month

    def get_months_entered(self): ## this needs to be corrected to have a dictionary
        month_name_list= []
        for key in self.months:
            month_name_list.append(key)
        return month_name_list
    def __str__(self):
        return str(self.assessment_year)

    @property
    def assessment_year(self):
        return self._assessment_year
    @assessment_year.setter
    def assessment_year(self,year):
        if isinstance (year,int):
            current_year=datetime.datetime.now().year
            if year < current_year -5:
                raise ValueError("Please enter the year between current year and previous 5 year")
            if year > current_year + 1:
                raise ValueError(f"Can prepare the report for {current_year+1} only, not further")
            else:
                self._assessment_year=year
        else:
            raise ValueError("Year should be an integer")

class Month ():
    def __init__(self, month):
        self.month =month
        self.hospitals = {}
    def add_hospital(self,hospital,hospital_name):
        self.hospitals[hospital_name]= hospital
    def get_hospital_name_list (self):
        hospital_names_list=[]
        for hospital in self.hospitals:
            hospital_names_list.append(hospital)
        return hospital_names_list

    def __str__(self):
        return f"{self.month},{self.assessment_year}"
    @property
    def month (self):
        return self._month

    @month.setter
    def month(self, value):
        if isinstance(value,int):
            if value <1 or value > 12:
                raise ValueError("Invalid Month Number")
            else:
                self._month = calendar.month_name[value]
        elif isinstance(value,str):
            if value.capitalize() not in calendar.month_name:
                raise ValueError("Invalid Month Name")
            else:
                self._month =value.capitalize()


class Hospital ():
    def __init__(self,name, rate,long_shift= 0 ,short_shift= 0,tds_percent=None):
        self.name = name
        self.long_shift = long_shift
        self.short_shift= short_shift
        self.rate = rate
        self.tds_percent = tds_percent
        self.tds_amount= 0
    def calculate_earnings (self):
        if self.tds_percent== None:
            lshift = (int(self.long_shift) * 12)* self.rate
            sshift = (int(self.short_shift)* 6)*self.rate
            return lshift+sshift
        else:
            lshift=(int(self.long_shift) * 12)* self.rate
            sshift = (int(self.short_shift)* 6)*self.rate
            total = lshift+sshift
            self.tds_amount =  (total* self.tds)/100
            total = total - self.tds_amount
            return total
    def calculate_totalhours (self):
        lshift =(int(self.long_shift) * 12)
        sshift = (int(self.long_shift) * 12)
        return lshift+sshift



    def __str__(self):
        return f"Hospital Name: {self.name}\n12hrShift: {self.long_shift}, 6hrShift: {self.short_shift}"

    @property

    def long_shift(self):
        return self._long_shift
    @long_shift.setter

    def long_shift(self,lshift):
        if isinstance(lshift,int):
            if lshift > 60:
                raise ValueError("Number of long shifts cannot be greater than 60 per month")
            self._long_shift = lshift
        else:
            raise ValueError("Number of long shifts  must be an Integer" )

    @property
    def short_shift(self):
        return self._short_shift
    @short_shift.setter

    def short_shift(self,sshift):
        if isinstance(sshift,int):
            if sshift > 120:
                raise ValueError("Number of short shifts cannot be greater than 120 per month")
            self._short_shift= sshift
        else:
            raise ValueError("Number of short shifts must be an integer")

