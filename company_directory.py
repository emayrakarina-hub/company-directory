
class Employee:
    def __init__ (self, emp_id, name, phone, email, department, title, location):
        self.emp_id = emp_id
        self.name  = name
        self.phone = phone
        self.email = email
        self.department = department
        self.title = title
        self.location = location

    def __str__ (self):
        return(
            f'{self.emp_id} | {self.name} | {self.phone} | {self.email} |'
            f'{self.department} | {self.title} |{self.location}'
        )



class CompanyDirectory:
    def __init__(self):
        self.employees = {}
    
    def add_employee(self, employee):
        if employee.emp_id in self.employees:
            print('Employee ID Already Exists.')
        else:
            self.employees[employee.emp_id] = employee
            print('Employee Added Successfully.')

    def get_employee(self, emp_id):
        return self.employees.get(emp_id, None)
    
    def update_employee(self, emp_id, **updates):
        employee = self.get_employee(emp_id)
        if not employee:
            print('Employee Not Found.')
            return
        
        for key, value in updates.items():
            if hasattr(employee, key):
                setattr(employee, key, value)

        print('Employee Updated Successfully.')

    def delete_employee(self, emp_id):
        if emp_id in self.employees:
            del self.employees[emp_id]
            print('Employee Deleted.')
        else:
            print('Employee Not Found.')

    def list_all(self):
        if not self.employees:
            print('No Employees In Directory.')
            return
        
        for emp in self.employees.values():
            print('-----------------')
            print(emp)

