class Person:
    def __init__(self,name,age,contact_info):
        self.name=name
        self.age=age
        self.contact_info=contact_info
    ...

class Doctor(Person):
    def __init__(self,name,age,contact_info,specialization,consultation_fee):
        super().__init__(name, age,contact_info)
        self.specialization=specialization
        self.consultation_fee=consultation_fee
    



class Patient(Person):
    def __init__(self,name,age,contact_info,patient_ID,medical_history):
            super().__init__(name, age,contact_info)
            self.patient_ID=patient_ID
            self.__medical_history=medical_history

    def update_medical_history(self, new_history):
        self.__medical_history = new_history

    def view_medical_history(self):
        return self.__medical_history



doctor1 = Doctor("Dr. Ahmad", 40, "0123456789",
                 "Cardiologist", 150)

patient1 = Patient("Ali", 25, "0198765432",
                   "P001", "No previous medical history")


print("Doctor:", doctor1.name)
print("Specialization:", doctor1.specialization)
print("Consultation fee: RM", doctor1.consultation_fee)


print("Patient:", patient1.name)
print("Patient ID:", patient1.patient_ID)
print("Medical history:", patient1.view_medical_history())