print("===== Hospital Appointment System =====")

patients = []


def add_patient():
    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    disease = input("Enter disease: ")

    patient = {
        "name": name,
        "age": age,
        "disease": disease
    }

    patients.append(patient)
    print("Patient added successfully!")


def view_patients():
    if len(patients) == 0:
        print("No patients found")
    else:
        print("\n===== Patient List =====")

        for patient in patients:
            print("Name:", patient["name"])
            print("Age:", patient["age"])
            print("Disease:", patient["disease"])
            print("-------------------")
def update_patients():
    name=input("Enter patients name to update:")
    for patient in patients:
        if patient["name"]==name:
            patient["age"]=int(input("enter new age: "))
            patient["disease"]=input("enter new disease: ")
            print("patient update sucessfully!")
            return
    print("patient not found")

doctors=[]

def add_doctors():
    name=input("enter name:")
    specialization=input("enter specialization:")

    doctor={
        "name":name,
        "specialization":specialization
    }
    doctors.append(doctor)
    print("Doctor added Sucessfully!")

def view_doctors():
    if len(doctors)==0:
        print("No doctor found:")
    else:
        print("\n=====Doctor List=====")

        for doctor in doctors:
            print("name:",doctor["name"])
            print("specialization:",doctor["specialization"])
            print("------------------------------")
def update_doctors():
    name=input("Enter a doctor update name: ")
    for doctor in doctors:
        if doctor["name"]==name:
            doctor["specialization"]=input("enter specialization: ")
            print("update doctor successfully!")
            return
    print("doctor not found")

appointments=[]
def book_appointment():
    patient_name = input("enter patient name: ")
    doctor_name = input("enter doctor name: ")
    date = input("enter appointment date: ")

    patient_found = False
    doctor_found = False

    for patient in patients:
        if patient["name"] == patient_name:
            patient_found = True
            break

    for doctor in doctors:
        if doctor["name"] == doctor_name:
            doctor_found = True
            break

    if patient_found == False:
        print("Patient not found")
        return

    if doctor_found == False:
        print("Doctor not found")
        return

    appointment = {
        "patient_name": patient_name,
        "doctor_name": doctor_name,
        "date": date
    }

    appointments.append(appointment)
    print("Appointment booked successfully!")

def view_appointments():
    if len(appointments)==0:
        print("no appointment found")
    else:
        print("\n======Appointment List======")

        for appointment in appointments:
            print("patient:",appointment["patient_name"])
            print("doctor:",appointment["doctor_name"])
            print("date:",appointment["date"])
            print("----------------------------")
def cancel_appointment():
    patient_name = input("Enter patient name: ")

    found = False

    for appointment in appointments:
        if appointment["patient_name"] == patient_name:
            appointments.remove(appointment)
            print("Appointment cancelled successfully!")
            found = True
            break

    if found == False:
        print("Appointment not found")

while True:
    print("\n===== Hospital Appointment System =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. update patients")
    print("4. Add Doctor")
    print("5. View Doctors")
    print("6.update doctor")
    print("7. Book Appointment")
    print("8. View Appointments")
    print("9. cancel appointment")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()

    elif choice == "2":
        view_patients()

    elif choice == "3":
        update_patients()

    elif choice == "4":
        add_doctors()
        

    elif choice == "5":
        view_doctors()

    elif choice == "6":
        update_doctors()

    elif choice == "7":
        book_appointment()

    elif choice == "8":
        view_appointments()

    elif choice == "9":
        cancel_appointment()
    elif choice=="10":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
