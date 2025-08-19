# class NegativeNumberError(Exception):
#     pass
# def check_number(num):
#     if num<0:
#         raise NegativeNumberError("negative number are not allowed!")
# try:
#     check_number(-10)
# except NegativeNumberError as e:
#     print(e)      

class NegativeNumberError(Exception):
    pass
def check_number(num):
    if num<0:
        raise NegativeNumberError("negative number are not allowed!")  
    
print(check_number(-10)) 
