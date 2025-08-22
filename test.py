from class_data import Assessment_Year,Month,Hospital,Doctor
import sys
import pickle
import os
import calendar


def main():
    while True:
        display_main_menu()
        choice=input("Enter your Choice: ")
        if choice ==   '1':
            create_doc()
        # enter data for existing files
        elif choice == '2':
                #find existing files in the directory
                pkl_files = find_pkl_files('.')
                if pkl_files:
                    print ("Below are the files found")
                    for i in range(len(pkl_files)):
                        print(f"{i+1}.",pkl_files[i])
                    while True:
                        choice= int(input("Enter your Choice to select the file: "))
                        if choice <=len(pkl_files):
                                with open(pkl_files[choice-1], 'rb') as file:
                                    data = pickle.load(file)
                                    year = data.assessment_year


                                while True:
                                    print("\n")
                                    print(f'Entering Data for {pkl_files[choice-1].split("_") [0]} for assessment year: {(pkl_files[choice-1].split("_") [1]).removesuffix(".pkl")} ')
                                    print("\n")
                                    display_file_menu()
                                    file_choice= input("Enter your Choice: ")
                                    if file_choice == '1':
                                        print("********************")
                                        print(data)
                                        print("********************")

                                    elif file_choice == '2':
                                         fixed_salary = int(input("Enter Fixed salary per month (only Numbers allowed): "))
                                         data.add_fixed_salary(fixed_salary)
                                         with open(pkl_files[choice-1], 'wb') as file:
                                              pickle.dump(data,file)
                                              print("\n***************************")
                                              print("Salary Added Successfully")
                                              print("***************************\n")



                                    elif file_choice == '3':
                                        print(year.get_months_entered())
                                        if year.get_months_entered()== []:
                                             print("No months entered")
                                        select_month= input("Enter Name of the month ").capitalize()
                                        if select_month in year.months:
                                             month_selected = year.months[select_month]
                                             while True:
                                                  print("\n****************************************************************************************")
                                                  print (f'Entering Data for {pkl_files[choice-1].split("_") [0]} for assessment year: {(pkl_files[choice-1].split("_") [1]).removesuffix(".pkl")} ')
                                                  print("****************************************************************************************\n")
                                                  print(f'for the month {select_month}')
                                                  print ("*******************************\n")
                                                  display_hospital_menu()
                                                  hospital_menu_choice = input("Enter Your Choice: ")
                                                  if hospital_menu_choice == '1':
                                                       hospital,hospital_name=create_hospital()
                                                       # adding the hospital object to the month
                                                       month_selected.add_hospital(hospital,hospital_name)
                                                       print(month_selected.get_hospital_name_list())  # Check if the hospital is added
                                                       with open(pkl_files[choice-1], 'wb') as file:
                                                            pickle.dump(data,file)
                                                            print("\n***************************")
                                                            print("Hospital Added Successfully")
                                                            print("***************************\n")
                                                  if hospital_menu_choice == '2':
                                                        print(month_selected.get_hospital_name_list())
                                                  if hospital_menu_choice == '3':
                                                       break
                                                  if hospital_menu_choice == '4':
                                                       sys.exit()


                                    elif file_choice =='4':
                                            break
                                    elif file_choice == '5':
                                            sys.exit()
                        break
                else:
                     print("\n**********************************************")
                     print("No exising files found , Pls create a new file")
                     print("**********************************************\n")
        elif choice == '3':
                sys.exit()

def create_doc():
    doc_name = input("Enter Doctor's Name with Dr. prefix: ")
    field = input("Enter the Specialization: ")
    doctor = Doctor(doc_name,field)
    assmnt_year = int(input("Enter Assessment Year: "))
    year = Assessment_Year(assmnt_year)
    doctor.add_year(year)
    #populate month objects
    for m in calendar.month_name[1:]:
         month = Month(m)
         year.add_month(month,m)

    # Create a new .pkl file
    with open(f'{doc_name}_{year}.pkl', 'wb') as file:
        pickle.dump(doctor,file)
        print("\n\n")
        print("File Created Successfully")
        print("\n\n")



def create_hospital():
    hospital_name= input("Enter Hospital name: ")
    long_shift = int(input("Enter the number of 12hr shifts done for the month: "))
    short_shift = int(input("Enter the number of 6hr shifts done for the month: "))
    hourly_rate= int(input("Enter the hourly rate paid by the hospital: "))
    while True:
        tds_choice= input("Does this hospital deduct Tds? (y/n): ")
        if tds_choice== 'y':
                while True:
                    tds_percentage = input("Enter tds percentage (only number allowed): ")
                    try:
                            tds_percentage = int(tds_percentage)
                            if tds_percentage >= 100 or tds_percentage <1:
                                print("Tds percentage should be between 1 and 100")
                            else:
                                hospital = Hospital(hospital_name,hourly_rate,long_shift,short_shift,tds_percentage)
                                return hospital,hospital_name

                    except ValueError:
                            pass
                            print("Only integers allowed")

                break

        elif tds_choice == 'n':
             hospital = Hospital(hospital_name,hourly_rate,long_shift,short_shift,)
             return hospital,hospital_name
        else:
             print("Error: Only y/n choice accepted")









def find_pkl_files(directory):
    pkl_files = [f for f in os.listdir(directory) if f.endswith('.pkl')]
    return pkl_files

def display_main_menu ():
    print("1.Create A New Doctor ")
    print("2.View or edit saved files")
    print("3.Exit")

def display_file_menu():
    print("1.Diplay Doctor Details")
    print("2.Add per month fixed salary ")
    print("3.Select month for which you want to enter or view details")
    print("4.Back to Main menul")
    print("5.Exit the Program")

def display_hospital_menu():
    print("1.Create a New Hospital")
    print("2.View entered Hospital details in the month")
    print("3.back to previous menu")
    print("4.Exit the Program")

main()
