a=int(input("enter first number"))
b=int(input("enter a operation \n1=add,\n2=multiplication,\n3=substraction,\n4=division"))
c=int(input("enter second number "))
if(b==1):
    print(a+b)
elif(b==2):
    print(a*b)
elif(b==3):
    print(a-b)
elif(b==4):
    if(c==0):
        print("division by zero is not possible")
    else:
        print(a/b)
else:
    print("invalid choice")        

          
