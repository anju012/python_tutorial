#task1
# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks   
#     def display_grade(self):
#         if(self.marks>=90):
#             grade="A"
#         elif(self.marks>=75):
#             grade="B" 
#         elif(self.marks>=50):
#             grade="c"
#         else:
#             print(f"failed") 
#         print(f"{self.name} Grade:{grade}")  

# std1=student("anju",80)
# std2=student("athi",55)                  
# std1.display_grade()
# std2.display_grade()




#task2
# class birds:
#     def sounds(self,sound):
#         print("Bird makes a sound")
# class parrot(birds):
#     def sounds(self):
#         print("parrot says hello..")
# class sparrow(birds):
#     def sounds(self):
#         print("sparrow chirps..") 
# def make_sounds(birds):
#     birds.sounds()
# birds_name1=parrot() 
# birds_name2=sparrow()
# make_sounds(birds_name1)
# make_sounds(birds_name2)


#task3
# class BankAc:
#     def __init__(self,name,balance):
#         self.name=name
#         self.__balance=balance
#     def deposite(self,amount):
#         if amount>0:   
#             self.__balance+=amount
#             print(f"Deposite Rs{amount}")
#     def withdraw(self,amount):
#         if (amount<=self.__balance):
#             self.__balance-=amount
#             print(f"withdrew Rs{amount}")  
#         else:
#             print(f"insufficient balance")
#     def get_balance(self):
#         return self.__balance
    
# account=BankAc("alice",1000)
# account.deposite(500)
# account.withdraw(200)
# print(f"final_balance:",account.get_balance())
# print(f"ac_balance:",account.__balance)


#task4
# class Book:
#     def __init__(self,title,author,copies):
#         self.title=title
#         self.author=author
#         self.copies=copies
#     def display_info(self):
#         print(f"{self.title},{self.author},{self.copies}")
# books = []
# for i in range(3):
#     title = input("Enter book title: ")
#     author = input("Enter author: ")
#     copies = int(input("Enter copies: "))
#     books.append(Book(title, author, copies))
#     print()


# search_title = input("Enter book title to search: ")

# found = False
# for book in books:
#     if book.title.lower() == search_title.lower():
#         book.display_info()
#         found = True
#         break

# if not found:
#     print("Book not available")            






        



                       
