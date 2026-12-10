class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print(f"Employee Name: {self.getName()}, Age: {self.getAge()}, ID: {self.employee_id}, Department: {self.department}")

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print(f"Patient Name: {self.getName()}, Age: {self.getAge()}, ID: {self.patient_id}, Disease: {self.disease}")

print("--- Enter Employee Details ---")
e_name = input("Enter name: ")
e_age = int(input("Enter age: "))
e_id = input("Enter employee ID: ")
e_dept = input("Enter department: ")

print("--- Enter Patient Details ---")
p_name = input("Enter name: ")
p_age = int(input("Enter age: "))
p_id = input("Enter patient ID: ")
p_disease = input("Enter disease: ")

emp = Employee(e_name, e_age, e_id, e_dept)
pat = Patient(p_name, p_age, p_id, p_disease)

print("\n--- Output Details ---")
emp.getEmployeeDetails()
pat.getPatientDetails()
