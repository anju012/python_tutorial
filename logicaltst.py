a=int(input("enter the size of the array"))
arr=list(map(int,input("enter array elements").split()))
largest_num=max(arr)
print("largest number",largest_num)

smallest_num=min(arr)
print("smallest number",smallest_num)

total_sum=sum(arr)
print("sum of the array",total_sum)

# even_numbers=[num for num in arr if num%2==0 ]
print("even numbers of the array",even_numbers)

odd_numbers=[num for num in arr if num%2!=0]
print("odd numbers of the array",odd_numbers)

even_count=len(even_nummbers)
print("count of even numbers",even_numbers)

odd_count=len(odd_numbers)
print('count of odd numbers',odd_count)

sum_odd=sum(odd_numbers)
print("sum of odd numbers",odd_sum)

sum_even=sum(even_numbers)
print("sum of even numbers",even_sum)





# a="hello world this is js"
# print(a.replace(" ","-"))






