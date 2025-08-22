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
    def save(self,filename= 'Tax_Liability'):
        if filename:
            with open (filename,'wb') as file:
                pickle.dump(self,file)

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
