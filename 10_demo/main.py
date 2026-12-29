from hospital_module import calculate_service_charge


class Patient:

    def __init__(self):
        self.patient_id=0
        self.patient_name=""
        self.age=0
        self.diease_name=""
        self.consultation_fee=0
        self.medical_charges=0
        self.service_charges=0
        self.total_bill=0

    def accept_details(self):
        self.patient_id=int(input("Enter Patient ID :: "))
        self.patient_name=input("Enter Patient Name :: ")
        self.age=int(input("Enter Patient Age :: "))

        if self.age<=0:
            raise ValueError("Age must be greater than zero")

        self.diease_name=input("Enter Disease NAme :: ")
        self.consultation_fee=float(input("Enter Consulation  Fees :: "))
        self.medical_charges=float(input("Enter Medical Charges :: "))

        if self.consultation_fee<0 or self.medical_charges<0:
            raise ValueError("Charges Cannot be Negative")


    def calculate_bill(self):

        self.service_charges=calculate_service_charge(self.consultation_fee)

        self.total_bill=(self.consultation_fee+self.medical_charges+self.service_charges)


    def display_details(self):
        print("\n\n ======== PATIENT DETAILS ==========")

        print("Patiend ID :: ",self.patient_id)
        print("Patiend NAme :: ",self.patient_name)
        print("Patiend Age :: ",self.age)
        print("Patiend Disease :: ",self.diease_name)

        print("\n\n ======== BILL DETAILS ==========")
        print("Consultation Fee :: ",self.consultation_fee)
        print("Medical Charges :: ",self.medical_charges)
        print("Service Charges :: ",self.service_charges)
        print("Total Bill :: ",self.total_bill)



try:
    p1=Patient()

    p1.accept_details()
    p1.calculate_bill()
    p1.display_details()

# write opr
    with open("patient.txt","a") as file:
        file.write("\n------- PATIENT DEATILS -------------\n")
        file.write("Patient ID :: "+str(p1.patient_id)+"\n")
        file.write("Patient NAme :: "+p1.patient_name+"\n")
        file.write("Patient Age :: "+str(p1.age)+"\n")
        file.write("Patient Disease :: "+p1.diease_name+"\n")
        file.write("Consulation Fees :: "+str(p1.consultation_fee)+"\n")
        file.write("Medical Charges :: "+str(p1.medical_charges)+"\n")
        file.write("Service Charges :: "+str(p1.service_charges)+"\n")
        file.write("Total Bill :: "+str(p1.total_bill)+"\n")

    print("\nPatient Record Saved Successfully ")

# read opr
    print("\n ======= ALL PATIENT DEATILS =========")

    with open("patient.txt","r") as file:
        data=file.read()
        print(data)

except ValueError as e:
    print("Invalid Input :: ",e)

except FileNotFoundError:
    print("Patient Record file NOt FOund")

except OSError:
    print("Error while Acessing FIle ")



    
