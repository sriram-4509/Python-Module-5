# Hierarchical Inheritance in Python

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
        return (
            f"Name: {self.getName()}, Age: {self.getAge()}, "
            f"Employee ID: {self.employee_id}, Department: {self.department}"
        )

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        return (
            f"Name: {self.getName()}, Age: {self.getAge()}, "
            f"Patient ID: {self.patient_id}, Disease: {self.disease}"
        )

print("--- Enter Employee Details ---")
emp_name = input("Employee Name: ")
emp_age = int(input("Employee Age: "))
emp_id = input("Employee ID: ")
emp_dept = input("Department: ")
emp = Employee(emp_name, emp_age, emp_id, emp_dept)

print("\n--- Enter Patient Details ---")
pat_name = input("Patient Name: ")
pat_age = int(input("Patient Age: "))
pat_id = input("Patient ID: ")
pat_disease = input("Disease: ")
pat = Patient(pat_name, pat_age, pat_id, pat_disease)

print("\nEmployee Details:", emp.getEmployeeDetails())
print("Patient Details:", pat.getPatientDetails())
