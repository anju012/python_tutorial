# class engine:
#     def start_engine(self):
#         print("engine started")
# class wheels:
#     def rotate(self):
#         print("wheels are  rotating")        #multiple inheritance
# class car(engine,wheels):
#     def drive(self):
#         print("car is driving")
# car=car()
# car.start_engine()    
# car.rotate()
# car.drive             


# class animal:
#     def speak(self):
#         print("animal speaks")
# class dog:
#     def speak(self):
#         print("dog barks")             
# class cat:
#     def speak(self):
#         print("cat meows") 
# dog=dog()                                         #hierarchical inheritance
# cat=cat()
# dog.speak()
# cat.speak()           


# class animal:
#     def __init__(self,name):
#         self.name=name
#     def speak(self):
#         print(f"{self.name}makes a sound")          #single inheritance
# class dog(animal):
#     def speak(self):
#         print(f"{self.name}says woof.") 
# dog=dog("buddy ")
# dog.speak()                   



# class cat:
#     def speak(self):
#         print("meow")
# class dog:
#     def speak(self):
#         print("woof") 

# def make_noice(animal):
#     try:
#         animal.speak()
#     except AttributeError:
#         print("animal does not speak")     
# cat=cat()
# dog=dog()
# make_noice(cat)
# make_noice(dog)             



# class animal:
#     def speak(self):
#         print("animal makes a sound")
# class dog(animal):
#     def speak(self):
#         print(" dog barks woof")
# class cat(animal):
#     def speak(self):
#         print("meow")         
# animal=[cat(),dog()] 
# for animal in animal:
#     animal.speak()



#multilevel(form)
# class A:
#     def methodA(self):
#         print("A method")

# class B(A):
#     def methodB(self):
#         print("B method")

# class C(B):
#     def methodC(self):
#         print("C method")

# c = C()
# c.methodA()
# c.methodB()
# c.methodC()


# Multilevel Inheritance Example
# class Grandparent:
#     def house(self):
#         print("Grandparent: Owns a big house.")

# class Parent(Grandparent):
#     def car(self):
#         print("Parent: Owns a car.")

# class Child(Parent):
#     def bike(self):
#         print("Child: Owns a bike.")

# # Creating object of Child
# obj = Child()
# obj.house()  # From Grandparent
# obj.car()    # From Parent
# obj.bike()   # From Child


#hybrid(form)
# class Parent:
#     def show(self):
#         print("Parent show")

# class Child(Parent):
#     def show(self):
#         print("Child show")

# Child().show()  # Output: Child show




# Hybrid Inheritance Example
# class Grandparent:
#     def family_name(self):
#         print("Family name: Sharma")

# class Parent1(Grandparent):
#     def skill1(self):
#         print("Parent1: Cooking skills.")

# class Parent2(Grandparent):
#     def skill2(self):
#         print("Parent2: Singing skills.")

# class Child(Parent1, Parent2):
#     def hobby(self):
#         print("Child: Loves painting.")

# # Creating object of Child
# obj = Child()
# obj.family_name()  # From Grandparent
# obj.skill1()       # From Parent1
# obj.skill2()       # From Parent2
# obj.hobby()        # From Child


        
 
