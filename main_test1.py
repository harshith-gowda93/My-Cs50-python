from class_test1 import Year,Doctor, Hospital, Month
import os
import sys
import pickle
from datetime import datetime
import calendar

def main():
    while True:
        #check for existing file
        pkl_files = find_pkl_files('.')
        if len(pkl_files) == 1:
            #Opening the file
            with open(pkl_files[0],'rb') as file:
                data = pickle.load(file)
                print ("\n**************************")
                print(f' File opened of {pkl_files[0].split('_')[1].removesuffix('.pkl')}' )
                print ("**************************\n")
                doc_name =pkl_files[0].split('_')[1].removesuffix('.pkl')
                #searching for exisiting doctor in the year object
                for doctor in data.doctors:
                    print(doctor)
                    if doctor == doc_name:
                        #if found assigning the object to doc_obj
                        doc_obj=data.doctors[doctor]

                        if doc_obj.hospitals:
                            #search for existing hospitals in doc obj
                            for i,hospital in enumerate(doc_obj.hospitals):
                                print(f'{i+1}.{hospital}')
                            while True:
                                try:
                                    print("Note:Enter c as option to create a new hospital")
                                    hosp_select = int(input("Choose the hospital to view or edit"))

                                    if hosp_select == 'c':
                                        ...
                                    # searching the hospital dict after the user has made their selection
                                    elif hosp_select  in range(len(doc_obj.hospitals)):
                                        for i,hospital in enumerate(doc_obj.hospitals):
                                            if i+1 == hosp_select:
                                                hosp_obj = doc_obj.hospitals[hospital]
                                            # Month menu to create months
                                                while True:
                                                    display_month_menu()
                                                    try:
                                                        month_menu_choice = int(input("Enter your Choice: "))
                                                        if month_menu_choice == 1:
                                                            month_name=create_month(hosp_obj)
                                                            with open(pkl_files[0],'wb') as file:
                                                                pickle.dump(data,file)
                                                                print("\n***********************")
                                                                print(f'{month_name} created and saved')
                                                                print("***********************\n")
                                                                break

                                                        elif month_menu_choice == 2:
                                                            break
                                                        elif month_menu_choice == 3:
                                                            sys.exit()
                                                    except ValueError:
                                                        print("Choice should be a number(integer)")

                                except ValueError:
                                    print("Only integers allowed")

                        else: # no hospital data found
                            while True:
                                display_in_file_menu()
                                try:
                                    in_file_choice = int(input("Enter your Choice: "))
                                    if in_file_choice == 1:
                                        hosp_name=create_hospital(doc_obj)
                                        hosp_obj = doc_obj.hospitals[hosp_name]
                                        while True:
                                            display_month_menu()
                                            try:
                                                month_menu_choice = int(input("Enter your Choice: "))
                                                if month_menu_choice == 1:
                                                    month_name=create_month(hosp_obj)
                                                    with open(pkl_files[0],'wb') as file:
                                                        pickle.dump(data,file)
                                                        print("\n***********************")
                                                        print(f'{hosp_name} created and saved. {month_name} added to it')
                                                        print("***********************\n")

                                                elif month_menu_choice == 2:
                                                    break
                                                elif month_menu_choice == 3:
                                                    sys.exit()
                                            except ValueError:
                                                print("Choice should be a number(integer)")


                                    elif in_file_choice == 2:
                                            break
                                    elif in_file_choice == 3:
                                        sys.exit()

                                except ValueError:
                                        print("Choice should be an integer")
                                        pass


        elif len(pkl_files) >1:
            for i, file in enumerate(pkl_files):
                print(f'{i+1}.{file}')

        elif len (pkl_files) == 0 :

            display_main_menu()
            while True:
                try:
                    m_m_choice = int(input("Enter your Choice: "))
                    if m_m_choice == 1:
                        #Year Object creation and storing it in assessment_year
                        year,assessment_year = add_year()
                        #doctor object creation
                        doc_name,doctor = create_doctor()
                        #adding doctor to assessment year object
                        if assessment_year.add_doctor(doc_name,doctor):
                            with open(f'{year}_{doc_name}.pkl','wb')as file:
                                pickle.dump(assessment_year,file)
                                print("File Created Successfully")
                                break
                    elif m_m_choice == 3:
                        sys.exit()

                except ValueError:
                    print ("Choice should be a number (integer)")
                    pass

        # for displaying the main menu
        display_main_menu()
        while True:
            try:
                m_m_choice = int(input("Enter your Choice: "))
                if m_m_choice == 1:
                    #Year Object creation and storing it in assessment_year
                    year,assessment_year = add_year()
                    #doctor object creation
                    doc_name,doctor = create_doctor()
                    #adding doctor to assessment year object
                    if assessment_year.add_doctor(doc_name,doctor):
                        with open(f'{year}_{doc_name}.pkl','wb')as file:
                            pickle.dump(assessment_year,file)
                            print("File Created Successfully")
                            break

                elif m_m_choice == 2:
                    #display saved files
                    ...

                elif m_m_choice == 3:
                    sys.exit()

            except ValueError:
                print ("Choice should be a number (integer)")
                pass









###### Functionas Apart from Main function #######


def find_pkl_files(directory):
    pkl_files = [f for f in os.listdir(directory) if f.endswith('.pkl')]
    return pkl_files

def display_main_menu():
    print("1.Create Doctor")
    print("2.View saved files")
    print("3.Exit")

def display_in_file_menu():
    print("1.Create new Hospital entry")
    print("2.View saved hospitals")
    print("3.Exit")

def display_month_menu():
    print("1.Create and enter details for current month")
    print("2.Go to previous menu")
    print("3.Exit the program")




def add_year():
    while True:
        try:
            year = int(input("Enter assessment year: "))
            assessment_year = Year(year)
            if year >=2020 and year <= datetime.now().year+1:
                assessment_year = Year(year)
                return year,assessment_year
            else:
                print(f'Only Years from 2020 to {datetime.now().year+1} allowed' )
        except ValueError:
            print("Only Integers allowed")


def create_doctor():
    doc_name= input("Enter Doctor Name with prefix Dr.")
    doc_specialization = input("Enter Doctor's Specialization: ")
    doctor = Doctor(doc_name,doc_specialization)
    return doc_name,doctor

def create_hospital(doc_obj):
    hosp_name = input("Hospital Name: ")
    rate= 0
    while True:
        try:
            rate = int(input("Enter hourly rate paid for locum dutie: "))
            break
        except ValueError:
            print ("Hourly rate should just be numbers without any prefixes")
            pass
    hospital = Hospital(hosp_name,rate)
    while True:
        tds = input("Is TDS deducted by the hospital before making the payment for locum duties? y/n: ")
        if tds == 'y':
            while True:
                try:
                    tds_percent = int(input("Enter tds percentage (just number without'%')"))
                    hospital.tds_percentage(tds_percent)
                    # print is for checking only - to be deteled
                    print (hospital.tds_percent)
                    doc_obj.hospitals[hosp_name]= hospital
                    return hosp_name

                except ValueError:
                    print ("tds should be an integer withot any suffixes")
                    pass
        elif tds == 'n':
            doc_obj.hospitals[hosp_name]= hospital
            return hosp_name

        else:
            print("Only y or n reponse allowed")


def create_month(hosp_obj):
    while True:
        month_name = input("Enter month name: ")
        if month_name in calendar.month_name:
            month = Month(month_name)
            hosp_obj.add_month(month_name,month)
            return month_name
        else:
            print("Invalid Month name")







main()
