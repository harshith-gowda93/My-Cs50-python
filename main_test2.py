from class_test1 import Year,Doctor, Hospital, Month
import os
import sys
import pickle
from datetime import datetime
import calendar
import textwrap
import time
import re

def main():
    border = "*" * 50
    print(f'\n{border}')
    print(textwrap.fill("Locum duties income tracker Software v.1",width =50,subsequent_indent=' '))
    print(f'{border}\n')
    flag = False
    while True:
        if flag:
            flag =False
        clear_screen()
        display_welcome_menu()
        w_m_choice = welcome_menu_choice()
        if w_m_choice == 1 : ## data entry
            while True:
                pkl_files=find_pkl_files('.')
                # if just one file found it directly selcts the file
                if pkl_files:
                    file_choice= 0
                    #more than 1 file found, user gets to select the file
                    if len(pkl_files) > 1 :
                        print ("\n**************************")
                        print (f'{len(pkl_files)} file/files found, select the file to proceed further')
                        print ("**************************\n")
                        file_choice = pkl_file_selection(pkl_files)
                        if file_choice == len(pkl_files):
                            break
                        elif file_choice == len(pkl_files)+1:
                            print("\n------------------------------------------------------------------------------")
                            print("Program Exited")
                            print("------------------------------------------------------------------------------\n")
                            sys.exit()
                    with open(pkl_files[file_choice],'rb') as file:
                        data = pickle.load(file)
                        # Delay of 2 seconds
                        clear_screen()
                        print ("**************************")
                        print(f' File opened for {pkl_files[file_choice].split('_')[1].removesuffix('.pkl')}' )
                        print ("**************************\n")
                    doc_name= pkl_files[file_choice].split('_')[1].removesuffix('.pkl')
                    doc_obj = data.doctors[doc_name]
                    if flag:
                        break
                    ## if there are hospitals created and stored in the pkl file
                    if doc_obj.hospitals:
                        while True:
                            clear_screen()
                            print ("**************************")
                            print(f"Hospitals found for  {doc_name} ")
                            print ("**************************\n")
                            # Hospital list display
                            display_hospital_list(doc_obj)
                            #user selection from hospital list
                            hosp_choice=choice_from_hospital_list(doc_obj)
                            #creating hosp_obj and assigning it to zero
                            hosp_obj = 0
                            # option to create new hospital entry
                            if hosp_choice == len(doc_obj.hospitals)+1:
                                display_create_hospital_menu()
                                create_hosp_choice = create_hospital_choice()
                                if create_hosp_choice == 1:
                                    hosp_obj = create_hospital(doc_obj)
                                    # saving the hospital
                                    print ("**************************")
                                    print(f"{hosp_obj.name} Created Successfully ")
                                    print ("**************************\n")
                                    with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)
                                        time.sleep(2)
                                elif create_hosp_choice ==2:
                                    break
                            # Exit to previous menu
                            elif hosp_choice == len(doc_obj.hospitals)+2:
                                flag= True
                                break
                            elif hosp_choice == len(doc_obj.hospitals)+3:
                                clear_screen()
                                print("\n------------------------------------------------------------------------------")
                                print("Program Exited")
                                print("------------------------------------------------------------------------------\n")
                                sys.exit()

                            #assigning hosp obj from user selected hospital object
                            else:
                                hosp_obj=select_hospital(hosp_choice,doc_obj)
                            clear_screen()
                            print ("**************************")
                            print(f'Entering data for {doc_name}\nHospital Name: {hosp_obj}')
                            print ("**************************\n")
                            #display hospital month menu
                            display_hospital_month_menu()
                            #hospital month selection
                            hosp_month_choice = select_hospital_month()
                            # for editing hospital infomration
                            if hosp_month_choice == 1:
                                clear_screen()
                                print ("**************************")
                                print(f'Entering data for:{doc_name} \nMaking changes for Hospital Name: {hosp_obj}')
                                print ("**************************\n")
                                display_edit_hospital_options()
                                select_edit_hospital(hosp_obj,doc_obj)
                                #saving the changes made to hospital details
                                with open (pkl_files[file_choice],'wb') as file:
                                    pickle.dump(data,file)
                            # for viewing /selecting month to enter data for month
                            elif hosp_month_choice == 2:
                                if hosp_obj.months:
                                    clear_screen()
                                    # user to select the required month
                                    month_obj=select_from_month_list(hosp_obj)
                                    # if user selects to go back to main menu
                                    if month_obj == None:
                                        break
                                    # Edit functions for the user selected month
                                    clear_screen()
                                    print ("**************************")
                                    print(f'Entering data for:{doc_name} \nHospital Name: {hosp_obj}\nMaking changes for {month_obj.month_name} month\nTotal 12hr shifts done in this month: {month_obj.l_shift}\nTotal 6hr shifts done in this month: {month_obj.s_shift}')
                                    print ("**************************\n")
                                    display_month_edit_menu()
                                    edit_month(month_obj,hosp_obj)
                                    # saving the changes made to the month
                                    with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)


                                #if no month Obj is found in the hosp.months dict
                                else:
                                    print(f'\nNo month entered for {hosp_obj.name}\n')
                                    print(f'Create a New month entr for {hosp_obj.name}\n')
                                    month_name=create_month(hosp_obj)
                                    print(f"{month_name} created ")
                                    display_month_edit_menu()
                                    edit_month(hosp_obj.months[month_name],hosp_obj)
                                    #saving the changes
                                    with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)

                            elif hosp_month_choice ==3:
                                    month_name=create_month(hosp_obj)
                                    if month_name == None:
                                        break
                                    print(f"{month_name} created ")
                                    display_month_edit_menu()
                                    edit_month(hosp_obj.months[month_name],hosp_obj)
                                    #saving the changes
                                    with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)

                            elif hosp_month_choice == 4:
                                if hosp_obj.months[calendar.month_name[datetime.now().month]]:
                                    month_obj = hosp_obj.months[calendar.month_name[datetime.now().month]]
                                    current_month_entry(month_obj,hosp_obj)
                                    with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)
                                else:
                                    print("\nError:Current month not found, please create current month and then start logging")
                                    time.sleep(2)




                            elif hosp_month_choice == 5:
                                break

                    else:
                        #if no hospital is found or if exit
                        display_create_hospital_menu()
                        create_hosp_choice = create_hospital_choice()
                        if create_hosp_choice == 1:
                            hosp_obj = create_hospital(doc_obj)
                            with open (pkl_files[file_choice],'wb') as file:
                                        pickle.dump(data,file)
                            print("\n*************************************")
                            print("Hospital Created Successfully. going back to main menu...")
                            print("*************************************\n")
                        elif create_hosp_choice ==2:
                            break

                else: # if no pkl files found in the directory
                    print ("\n************************************************************************")
                    print ("No Saved files found . Create assessment year and add Doctor informaiton")
                    print ("************************************************************************\n")
                    #Create assessment year and doc
                    year_obj,doc_obj=create_doctor()
                    with open (f'{year_obj.year}_{doc_obj.doc_name}.pkl','wb')as file:
                        pickle.dump(year_obj,file)
                        print("\n**************************")
                        print ("File Created Successfully")
                        print("**************************\n")
                    # For creating a new hospital
                    display_create_hospital_menu()
                    create_hosp_choice = create_hospital_choice()
                    if create_hosp_choice == 1:
                        hosp_obj = create_hospital(doc_obj)
                        with open (f'{year_obj.year}_{doc_obj.doc_name}.pkl','wb')as file:
                            pickle.dump(year_obj,file)
                            print("\n**************************")
                            print ("File Created Successfully")
                            print("**************************\n")

                    elif create_hosp_choice ==2:
                        break
        if w_m_choice == 2:
            #Create assessment year and doc
            year_obj,doc_obj=create_doctor()
            pkl_files = find_pkl_files('.')
            if f'{year_obj.year}_{doc_obj.doc_name}.pkl' in pkl_files:
                print("File for this doctor already exists")
                time.sleep(2)
            else:
                with open (f'{year_obj.year}_{doc_obj.doc_name}.pkl','wb')as file:
                    pickle.dump(year_obj,file)
                    print("\n**************************")
                    print ("File Created Successfully")
                    print("**************************\n")
                # For creating a new hospital
                display_create_hospital_menu()
                create_hosp_choice = create_hospital_choice()
                if create_hosp_choice == 1:
                    hosp_obj = create_hospital(doc_obj)
                    with open (f'{year_obj.year}_{doc_obj.doc_name}.pkl','wb')as file:
                        pickle.dump(year_obj,file)
                        print("\n**************************")
                        print ("File Created Successfully")
                        print("**************************\n")


        #View or Generate reports
        if w_m_choice == 3:
            while True:
                pkl_files=find_pkl_files('.')
                # if just one file found it directly selcts the file
                if pkl_files:
                    file_choice= 0
                    #more than 1 file found, user gets to select the file
                    if len(pkl_files) > 1 :
                        print ("\n**************************")
                        print (f'{len(pkl_files)} file/files found, select the file to proceed further')
                        print ("**************************\n")
                        file_choice = pkl_file_selection(pkl_files)
                        if file_choice == len(pkl_files):
                            break
                        elif file_choice == len(pkl_files)+1:
                            print("\n------------------------------------------------------------------------------")
                            print("Program Exited")
                            print("------------------------------------------------------------------------------\n")
                            sys.exit()
                    with open(pkl_files[file_choice],'rb') as file:
                        data = pickle.load(file)
                        while True:
                            clear_screen()
                            print ("**************************")
                            print(f' File opened for {pkl_files[file_choice].split('_')[1].removesuffix('.pkl')}' )
                            print ("**************************\n")
                            doc_name= pkl_files[file_choice].split('_')[1].removesuffix('.pkl')
                            doc_obj = data.doctors[doc_name]
                            display_report_generation_menu()
                            r_g_choice = select_from_report_generation()






        # Delete Files
        if w_m_choice == 4:

            #finding pkl files
            pkl_files= find_pkl_files('.')
            #choice of
            if pkl_files:
                print("\n*******************************")
                print("File/files found choose from it")
                print("*******************************\n")
            elif not pkl_files:
                print("\n**************************")
                print("NO files Found")
                print("**************************\n")
                break

            choice=pkl_file_selection(pkl_files)

            if choice < len(pkl_files):
                while True:
                    response = input(f'confirm delete {pkl_files[choice]} and all its contents? (y/n)')
                    if response in ['y','Y']:
                        print(f'{pkl_files[choice]} file deleted successfully')
                        os.remove(f'{pkl_files[choice]}')
                        break
                    elif response in ['n','N']:
                        break
                    else:
                        print("Choice should be only y or n")
            elif choice == len(pkl_files):
                print("\n**************************")
                print("Main menu")
                print("**************************\n")
            elif choice == len(pkl_files)+1:
                clear_screen()
                print("\n------------------------------------------------------------------------------")
                print("Program Exited")
                print("------------------------------------------------------------------------------\n")
                sys.exit()



        if w_m_choice == 5:
            clear_screen()
            print("\n------------------------------------------------------------------------------")
            print("Program Exited")
            print("------------------------------------------------------------------------------\n")
            sys.exit()




def display_welcome_menu():
    print("**************************")
    print("Main menu")
    print("**************************\n")
    print("1.Enter Data ")
    print("2.Create a new Doctor and assessment year")
    print("3.View / Generate Reports")
    print("4.Delete Files")
    print("5.Exit\n")

def welcome_menu_choice():
    while True:
        try:
            w_m_choice = int(input("\nEnter your choice: "))
            if w_m_choice >5:
                print("Error: Choice should be within the provided menu choices")
            else:
                return w_m_choice

        except ValueError:
            print ("Error: Choice should be an integer ")
            pass

def find_pkl_files(directory):
    pkl_files = [f for f in os.listdir(directory) if f.endswith(".pkl")]
    return pkl_files

def pkl_file_selection(pkl):
    for i,f in enumerate(pkl):
        print(f'{i+1}.{f}')
    print(f'\n{len(pkl)+1}.Go Back to Previous Menu')
    print(f'{len(pkl)+2}.Exit the program\n')
    while True:
        try:
            choice = int(input("\nEnter Your Choice: "))
            if choice > len(pkl)+2:
                print("Error: Choice Should be withing the provided choices")
            else:
                return choice -1
        except ValueError:
            print ("Error: Choice should be an integer ")
            pass

def display_hospital_list(doc_obj):#### incomplete
    # Printing hospital names
    print ("************************************************************************************")
    print("Choose Hospital to enter/modify details from the list or choose to  add a new hospital")
    print ("************************************************************************************\n")
    for i,hospital in enumerate(doc_obj.hospitals):
        print(f'{i+1}.{hospital}')
    print(f'\n{len(doc_obj.hospitals)+1}.Create a New Hospital')
    print(f'{len(doc_obj.hospitals)+2}.Go Back to Previous Menu')
    print(f'{len(doc_obj.hospitals)+3}.Exit the program\n')

def choice_from_hospital_list(doc_obj):
    while True:
        try:
            choice = int(input("Enter Your Choice: "))
            if choice > len(doc_obj.hospitals)+3:
                print("Error: Choice Should be withing the provided choices")
            else:
                return choice
        except ValueError:
            print ("Error: Choice should be an integer ")
            pass

def select_hospital(hosp_choice,doc_obj):
    for i,hospital in enumerate(doc_obj.hospitals):
        if i+1 == hosp_choice:
            return doc_obj.hospitals[hospital]

def display_hospital_month_menu():
    print("\n1.Edit hospital information")
    print("2.View/select month to enter data")
    print("3.Create/Add month")
    print("4.Log data for current month")
    print("5.Go back to selecting hospital\n")

def select_hospital_month():
    while True:
        try:
            choice = int(input("\nEnter Your Choice: "))
            if choice > 5:
                print("Error: Choice Should be withing the provided choices")
            else:
                return choice
        except ValueError:
            print ("Error: Choice should be an integer ")
            pass

def display_edit_hospital_options():
    print ("\n1.Change Hospital Name")
    print ("2.Change rate per hour ")
    print ("3.Change Tds info")
    print ("4.Delete Hospital")
    print ("5.Go Back to previous menu\n")

def select_edit_hospital(hosp_obj,doc_obj):
    flag =False
    while True:
        try:
            choice = int(input("\nEnter Your Choice Error checl: "))
            if choice > 5:
                print("\nError: Choice Should be withing the provided choices")
            # change hospital name
            elif choice == 1:
                hosp_name = input("Enter the Hospital Name: ")
                print (f'\nhospital name changed from {hosp_obj} to {hosp_name}')
                hosp_obj.name = hosp_name
                time.sleep(2)
                break
            # change rate
            elif choice == 2:
                rate = input("\nEnter rate per hour paid by the hospital")
                print (f'\nrate per hour for {hosp_obj} changed from {hosp_obj.rate} to {rate}')
                hosp_obj.rate= rate
                time.sleep(2)
                break
            # change Tds info
            elif choice == 3:
                while True:
                    try:
                        tds = int(input("\nEnter TDS Percentage without any prefixes: "))
                        if tds > 100 or tds<1:
                            print("\nError while editing TDS info: TDS should be between 1 and 100")
                        else:
                            print (f'\nTDS info for hospital {hosp_obj} changed from {hosp_obj.tds_percent} to {rate}')
                            hosp_obj.tds_percentage(tds)
                            flag = True
                            time.sleep(2)
                            break
                    except ValueError:
                        print("\nError while editing TDS info: TDS percentage should be an integer")
                        pass
            #Delete Hospital
            elif choice == 4:
                while True:
                    confirm = input(f'\nconfirm delete {hosp_obj} ? (y/n): ')
                    hosp_name = hosp_obj.name
                    if confirm in ['y','Y']:
                        print("\n*************************************")
                        print("Hospital Deleted Successfully. going back to Previous menu...")
                        print("*************************************\n")
                        del doc_obj.hospitals[hosp_name]
                        flag = True
                        time.sleep(2)
                        break

                    elif confirm in ['n','N']:
                        flag = True
                        break

            elif choice == 5:
                break
            if flag:
                break

        except ValueError:
            print ("Error: Choice should be an integer ")
            pass


def select_from_month_list(hosp_obj):
    #printing month names for selection
    print("\n*************************************************")
    print(f'Months entered for {hosp_obj.name}\nSelect the month to edit the data')
    print("*************************************************")
    for i, month in enumerate(hosp_obj.months):
        print (f'{i+1}.{month}')
    print(f'\n{len(hosp_obj.months)+1}.Go back to hospital_month menu')
    while True:
        try:
            choice = int(input("\nEnter your choice: "))
            if choice > len(hosp_obj.months)+1:
                print ("\nError choice should be within the displayed choices")
            elif choice == len(hosp_obj.months)+1:
                break
            else:
                for i, month in enumerate(hosp_obj.months):
                    if i+1 == choice:
                        return hosp_obj.months[month]
        except ValueError:
            print("\nChoice should be an integer - select from month list ")
            pass

def current_month_entry(month_obj,hosp_obj):
    flag = False
    while True:
        clear_screen()
        print ("**************************")
        print( f'Hospital Name: {hosp_obj}')
        print ("**************************")
        print(f'Logging data for {month_obj.month_name} month')
        print ("**************************")
        print(f'Total 12hr shifts done in this month: {month_obj.l_shift}\nTotal 6hr shifts done in this month: {month_obj.s_shift}')
        print ("**************************")
        print("\n1.Log 12 hr shift for today")
        print("2.Log 6hr shift for today")
        print("3.Enter total hours of 12hr and 6hr shift maually\n")
        print("4.Back to previous menu\n")
        while True:
            try:
                choice = int(input("\nEnter your choice: "))
                if choice == 1:
                    print(f'\nTotal 12 hr shifts for {month_obj.month_name}: {month_obj.l_shift}')
                    month_obj.log_l_shift()
                    print (f'\n12hr shift logged successfully, current total 12 hr shift for month {month_obj.month_name}: {month_obj.l_shift}')
                    time.sleep(2)
                    break
                elif choice == 2:
                    print(f'Total 6 hr shifts for {month_obj.month_name}: {month_obj.s_shift}')
                    month_obj.log_s_shift()
                    print (f'\n6hr shift logged successfully, current total 6hr shift for month {month_obj.month_name}: {month_obj.l_shift}')
                    time.sleep(2)
                    break
                # for entering total 12hr shift and 6hr shift manually
                elif choice == 3:
                    try:
                        while True:
                            lshift = int(input(f'\nEnter number of 12hr shifts done for the month {month_obj.month_name}: '))
                            sshift = int(input(f'\nEnter number of 6hr shifts done for the month {month_obj.month_name}: '))
                            if lshift > 56:
                                print("Error: total 12 hours shift per month cannot exceed 56")
                            elif sshift > 112:
                                print("Error: total 6 hour shift per month cannot exceed 112")
                            else:
                                month_obj.l_shift = lshift
                                month_obj.s_shift = sshift
                                print(f'\nChanges for {month_obj.month_name} month made successfully.\nCurrent total no of 12hr shift: {month_obj.l_shift}\nCurrent total no of 6hr Shift: {month_obj.s_shift}')
                                time.sleep(2)
                                flag = True
                                break
                    except ValueError:
                        print ("\nShifts to be an integer")
                elif choice == 4:
                    flag = True
                    break

            except ValueError:
                print("\nChoice should be an integer")
        if flag:
            break


def display_month_edit_menu():
    print("\n1.Enter total number of 12hr shift and 6hr shift done in a month")
    print("2.Delete month")
    print("3.Go back to previous menu\n")

def edit_month(month_obj,hosp_obj):
    flag=False
    while True:
        try:
            choice = int(input("\nEnter your Choice: "))
            if choice >3:
                print("\nChoice should be within the displayed options")
            elif choice == 1:
                try:
                    while True:
                        lshift = int(input(f'\nEnter number of 12hr shifts done for the month {month_obj.month_name}: '))
                        sshift = int(input(f'\nEnter number of 6hr shifts done for the month {month_obj.month_name}: '))
                        if lshift > 56:
                            print("\nError: total 12 hours shift per month cannot exceed 56")
                        elif sshift > 112:
                            print("\nError: total 6 hour shift per month cannot exceed 112")
                        else:
                            month_obj.l_shift = lshift
                            month_obj.s_shift = sshift
                            print(f'\nChanges to {month_obj.month_name} month made successfully.\nCurrent total no of 12hr shift: {month_obj.l_shift}\nCurrent total no of 6hr Shift: {month_obj.s_shift}')
                            flag = True
                            break

                except ValueError:
                    print ("\nError:Shifts to be an integer")
            elif choice ==2:
                print(f'\n{month_obj.month_name} deleted successfully')
                del hosp_obj.months[month_obj.month_name]
                break
            elif choice == 3:
                break
            if flag:
                break



        except ValueError:
            print("\nChoice should be an integer")


def create_month(hosp_obj):
    while True:
        month_name = input("\nEnter Month name: ").capitalize()
        if month_name in calendar.month_name:
            if month_name not in hosp_obj.months:
                hosp_obj.months[month_name]= Month(month_name)
                return month_name
            else:
                print("\nError: Month  already exists")
                break
        elif month_name not in calendar.month_name:
            print("\nError: Not a Valid month name (month name should be full name Eg.January)")



def display_create_hospital_menu():
    print("1.Create a new hospital")
    print("2.Exit")

def create_hospital_choice():
    while True:
        try:
            choice = int(input("\nEnter your Choice: "))
            if choice >2:
                print("Choice should be within the displayed options")
            else:
                return choice
        except ValueError:
            print("Choice should be an integer")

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
    doc_obj.hospitals[hosp_name] = Hospital(hosp_name,rate)
    while True:
        tds = input("Is TDS deducted by the hospital before making the payment for locum duties? y/n: ")
        if tds == 'y':
            while True:
                try:
                    tds_percent = int(input("Enter tds percentage (just number without'%')"))
                    doc_obj.hospitals[hosp_name].tds_percentage(tds_percent)
                    return doc_obj.hospitals[hosp_name]

                except ValueError:
                    print ("tds should be an integer withot any suffixes")
                    pass
        elif tds == 'n':
            return doc_obj.hospitals[hosp_name]
        else :
            print("Only y or n response is allowed")

def create_doctor():
    assessment_year= None
    while True:
        try:
            year = int(input("Enter assessment year: "))
            if year >=2020 and year <= datetime.now().year+1:
                assessment_year = Year(year)
                break
            else:
                print(f'Only Years from 2020 to {datetime.now().year+1} allowed' )
        except ValueError:
            print("Only Integers allowed")
    while True:
        doc_name= input("Enter Doctor Name with prefix 'Dr.' : ")
        doc_specialization = input("Enter Doctor's Specialization: ")
        if re.search(r'Dr\.\w+',doc_name):
            assessment_year.doctors[doc_name] = Doctor(doc_name,doc_specialization)
            return assessment_year, assessment_year.doctors[doc_name]
        else:
            print('Doctor name is accepted  in this "Dr.Name" format only')


def clear_screen():
    os.system('cls'if os.name =='nt'else 'clear')


#############REPORT GENERAION CODE##########################

def display_report_generation_menu():
    print("1.View monthly reports")
    print("2.View Yearly reports")
    print("3.Back to Main menu")
    print("4.Exit the Program")

def select_from_report_generation():
    ...

main()
