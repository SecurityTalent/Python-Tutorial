

# print("Hello String")
# print('Hello world')


# a = """lorrem ipdum sit amet 
# sdfsadf
# asdfsadf
# aaaaaaaaaaaaaaaaaaaa
# """



# for i in a:
#     print(i)
# print(len(a))




# Check String

# text = "This Best things is life are free!"
# if "free" in text:
#     print("Yes Disting Disting")

# print("expensive" not in text) 



# txt = "The best things in life are free!"
# if "expensive" not in txt:
#   print("No, 'expensive' is NOT present.")



# Python - Slicing Strings

# b = 'Hello world'
# print(b[2:5])
# print(b[:5])



# # Negative Indexing
# print(b[-5: -2])

# print(b[: -2])



# a = " Hello, World! "
# print(a.upper())


# print(a.lower())
# print(a.strip())


# print(a.replace("H", "F"))



# Split String
# a = "Hello, World!"
# print(a.split(",")) 
# print(a.split(",")[1]) 

# a = "Hello "
# b = "world"
# c = a + b
# print(c)


# # Format - Strings

# age = 36
# #This will produce an error:
# txt = f"My name is John, I am {age}"
# print(txt)


# # Placeholders and Modifiers
# price  = 34
# text = f"this price is {price} TK"
# print(text)



# price = 23
# txt = f'This price is {price:.2f} TK'
# print(txt)


# Escape Characters

# text = "we are the so-called \"vikings\" for the north"




# Escape Characters

# \' 	Single Quote 	
# \\ 	Backslash 	
# \n 	New Line 	
# \r 	Carriage Return 	
# \t 	Tab 	
# \b 	Backspace 	
# \f 	Form Feed 	
# \ooo 	Octal value 	
# \xhh 	Hex value

# text = "Hello \"\n World"
# print(text)


# String Methods
# Note: All string methods return new values. They do not change the original string.



# Python String capitalize() Method
# Converts the first character to upper case

# text = "Hello World"
# print(text.capitalize())


# txt = "python is FUN!"
# x = txt.capitalize()
# print (x) 

# Converts string into lower case
# print(txt.casefold())


# Print the word "banana", taking up the space of 20 characters, with "banana" in the middle:

# txt = "banana"
# x = txt.center(20)
# print(x) 


# txt = "banana"
# x = txt.center(20, "O")
# print(x) 

# txt = "I love apples, apple are my favorite fruit"
# x = txt.count("apple")
# print(x) 


# https://www.w3schools.com/python/python_ref_string.asp

# name = "Mehedi"
# age = 25
# text = "My name is {} and I am {} years old"
# print(text.format(name, age))


# format_map()
# data = {
#     "name": "Mehedi",
#     "age": 25
# }

# text = "My name is {name} and I am {age} years old"

# print(text.format_map(data))



data = {
    "name": "Mehedi Hasa"
}
text = "My Name is {name}"
print(text.format_map(data))


# join()
words = ["Python", "Java", "C++"]
result = " ".join(words)
print(result)


# lstrip()
text = "   Python"
print(text.lstrip())

text = "###Python"
print(text.lstrip("#"))

# partition()
text = "Python is awesome"
print(text.partition("is"))


# replace()
text = "I love Java"
print(text.replace("Java", "Python"))

# splitlines()
text = "Hello\nWorld\nPython"
print(text.splitlines())


#! কোন Method-গুলো বেশি গুরুত্বপূর্ণ?

# Method	বাস্তব ব্যবহার
# split()	Input বা Log ভাগ করা
# join()	Data একসঙ্গে যুক্ত করা
# replace()	Text পরিবর্তন করা
# strip()	Extra whitespace সরানো
# find()	Text খুঁজে বের করা
# startswith()	File বা URL যাচাই
# endswith()	File extension যাচাই
# lower()	Case normalization
# encode()	String থেকে Bytes তৈরি
# count()	নির্দিষ্ট Text গণনা
# isnumeric()	Numeric input পরীক্ষা
# format()	Dynamic text তৈরি