# class Car:
#     def __init__(self,color,model,year):
#         self.color=color
#         self.model=model
#         self.year=year
#     def feature(self):
#         print(f"color:{self.color},model:{self.model},year:{self.year}")

# car1=Car("blue","toyota",2020)    
# car1.feature()  
      
# class Employee:
#     def __init__(self,name,age,position,salary):
#         self.name=name
#         self.age=age
#         self.position=position
#         self.salary=salary
#     def details(self):
#         print(f"name:{self.name},age={self.age},position={self.position},salary={self.salary}")   
# employee1=Employee("anju",20,"trainee",10000) 
# employee2=Employee("akash",22,"HRO",50000)
# employee1.details() 
# employee2.details() 
# employee1.age=21  #reassining
# employee1.details()

# print(employee1.salary)  #access methods


# class Employee:
#     def viewdetails(self,name,age,position,salary):
#         self.name=name
#         self.age=age
#         self.position=position
#         self.salary=salary
#     def details(self):
#         print(f"name:{self.name},age={self.age},position={self.position},salary={self.salary}")   
# employee1=Employee()  
# employee2=Employee()      
# employee1.viewdetails("anju",20,"trainee",10000)
# employee1.details()




#loosly coupled
# class Company:
#     def __init__(self,name,location):
#         self.name=name
#         self.location=location

# class Employee:
#     def __init__(self,name,position,comp:Company):
#         self.name=name
#         self.position=position
#         self.comp=comp

#     def display_info(self):
#         print(f"name={self.name}")
#         print(f"position={self.position}")
#         print(f"company={self.comp.name}")
#         print(f"location={self.comp.location}")

# emp1=Employee("athi","manager",Company("wipro","calicut"))
# emp1.display_info()




# tightly coupled.
# class Company:
#     def __init__(self,cname,location):
#         self.cname=cname
#         self.location=location

# class Employee:
#     def __init__(self,name,position,cname,location):
#         self.name=name
#         self.position=position
#         self.comp=Company(cname,location)

#     def display_info(self):
#         print(f"name={self.name}")
#         print(f"position={self.position}")
#         print(f"company={self.comp.cname}")
#         print(f"location={self.comp.location}")

# emp1=Employee("athi","manager","wipro","calicut")
# emp1.display_info()




class Company:
    class Employee:
        def __init__(self,cname,location):
            self.cname=cname
            self.location=location

    def __init__(self,name,position,cname,location):
        self.name=name
        self.position=position
        self.comp=Company.Employee(cname,location)

    def display_info(self):
        print(f"name={self.name}")
        print(f"position={self.position}")
        print(f"company={self.comp.cname}")
        print(f"location={self.comp.location}")

emp1=Company("athi","manager","wipro","calicut")
emp1.display_info()









        

