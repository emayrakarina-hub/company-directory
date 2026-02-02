
from company_directory import Employee, CompanyDirectory

directory = CompanyDirectory()


##ADD EMPLOYEES##
emp1 = Employee('101', 'Samantha Lopez', '555-5555', 'samantha@gmail.com', 'Sales', 'Sales Manager', 'Houston')
emp2 = Employee('102', 'Jose Martinez', '444-4444', 'marinezJose@gmail.com', 'HR', 'Recruiter', 'Katy')
emp3 = Employee('103', 'Carlos Garcia', '222-2222', 'carlosegar@gmail.com', 'Marketing', 'Social Media Manager', 'Sugarland')
emp4 = Employee('104', 'Thomas Will', '111-1111', 'thomasWill@yahoo.com', 'Customer Service', 'Call Center Agent', 'Woodlands')


directory.add_employee(emp1)
directory.add_employee(emp2)
directory.add_employee(emp3)
directory.add_employee(emp4)

##LIST ALL##
directory.list_all()

##UPDATE##
directory.update_employee('101', phone='555-9999')

##GET##
print('\nUpdated Employee: ')
print(directory.get_employee('102'))

##DELETE##
directory.delete_employee('103')

##LIST##
print('\nAfter Deletion:')
directory.list_all()