str=input("enter the word to check:")
length=len(str)
right=length-1
left=0
flag=0
while (left<=right):
    if(str[right]==str[left]):
        right=right-1
        left=left+1
    else:
        # flag=1
        break
if(flag==1):
    print("not palindrome")
else:
    print("palindrome")

