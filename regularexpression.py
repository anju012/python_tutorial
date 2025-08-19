import re
# text="there are 3 apples and 5 orange"
# matches=re.findall(r"\d",text)
# print(matches)

# text="hello world"
# match=re.match(r"hello",text)
# print(match)


# text="hello world"
# match=re.search(r"hello",text)
# print(match)

# text="there are 3 apples and 5 orange"
# numbers=re.findall(r"\D",text)
# print(numbers)

# text="there are 3 apples and 5 orange"
# numbers=re.findall(r"\D+",text)
# print(numbers)

# text="there are 33 apples and 50 orange"
# numbers=re.findall(r"\d+",text)
# print(numbers)

# text="hello 123,welcome 456"
# new_text=re.sub(r"\D+","123",text)
# print(new_text)

# text="hello 123,welcome 456"
# new_text=re.sub(r"\d+","abc",text)
# print(new_text)

# text="hello world"
# match=re.search(r"Hello",text,re.IGNORECASE)     #CAPITAL AND SMALL LETTER ALSO WORK
# print(match)

# text="""hy how are you
# hope you are 
# keeping fine"""
# match=re.search(r"^keeping fine",text,re.MULTILINE)
# print("with MULTILINE:",match)


# text="""hy how are you
# hope you are 
# keeping fine"""
# match=re.search(r"fine$",text,re.MULTILINE)
# print("with MULTILINE:",match)


# text="""hy how are you
# hope you are 
# keeping fine"""
# match=re.search(r"u.h",text,re.DOTALL)
# print(match.group())


# text="apple,orange;banana,grape"
# fruits=re.split(r"[,;]",text)
# print(fruits)


