def digit_sum(n):
    total = 0
    for digit in str(n):
        total += int(digit)
    return total


S = int(input("Enter digit sum (S): "))
D = int(input("Enter divisor (D): "))


num = 1
while True:
    if digit_sum(num) == S and num % D == 0:
        print("Smallest number is:", num)
        break
    num += 1



















    # S = int(input("Enter the desired digit sum (S): "))
# D = int(input("Enter the divisor (D): "))

# def digit_sum(num):
#     return sum(int(d) for d in str(num))

# num = 1
# while True:
#     if digit_sum(num) == S and num % D == 0:
#         print(f"Smallest number with digit sum {S} and divisible by {D} is: {num}")
#         break
#     num += 1