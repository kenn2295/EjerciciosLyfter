class Employee:
    def __init__(self,_name,_salary):
        self._name = _name
        self.salary = _salary
    
    @property
    def salary(self):
        return self._salary
    
    @property
    def name(self):
        return self._name
    
    @salary.setter
    def salary(self,value):
        if value < 0:
            raise ValueError("El salario no puede ser negativo")
        self._salary = value
    
    def promote(self,percent):
        self.salary += self.salary * percent 
        return percent

employee = Employee("Kenneth",1000)
employee.promote(0.1)
print(employee.salary)
        