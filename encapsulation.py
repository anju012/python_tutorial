class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary   #private
    def display(self):
        print(f"name:{self.name}\n salary:{self.__salary}")   
    def update_salary(self,new_salary):
        self.__salary=new_salary
emp=employee("anju",50000)
emp.display()
emp.name="vanya"
emp.update_salary(80000)
emp.display()

