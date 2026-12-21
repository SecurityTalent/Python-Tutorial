
# #! Built-in Data Types

# # Text Type: 	str
# # Numeric Types: 	int, float, complex
# # Sequence Types: 	list, tuple, range
# # Mapping Type: 	dict
# # Set Types: 	set, frozenset
# # Boolean Type: 	bool
# # Binary Types: 	bytes, bytearray, memoryview
# # None Type: 	NoneType

# #! Setting the Data Type

# # a = "Hello World" # str
# # b = 20 # int
# # c = 20.3 # float
# # d = 1j #complex
# # e = ["apple", "banana", "cherry"] 	# list
# # f = ("apple", "banana", "cherry") 	# tuple
# # g = range(6) 	# range
# # h = {"name" : "John", "age" : 36} 	# dict
# # i = {"apple", "banana", "cherry"} 	# set
# # j = frozenset({"apple", "banana", "cherry"}) 	# frozenset
# # k = True 	# bool
# # l = b"Hello" 	# bytes
# # m = bytearray(5) 	# bytearray 	
# # n = memoryview(bytes(5)) 	# memoryview 	
# # o = None 	# NoneType


# #! Setting the Specific Data Type
# # x = str("Hello World") 	str 	
# # x = int(20) 	int 	
# # x = float(20.5) 	float 	
# # x = complex(1j) 	complex 	
# # x = list(("apple", "banana", "cherry")) 	list 	
# # x = tuple(("apple", "banana", "cherry")) 	tuple 	
# # x = range(6) 	range 	
# # x = dict(name="John", age=36) 	dict 	
# # x = set(("apple", "banana", "cherry")) 	set 	
# # x = frozenset(("apple", "banana", "cherry")) 	frozenset 	
# # x = bool(5) 	bool 	
# # x = bytes(5) 	bytes 	
# # x = bytearray(5) 	bytearray 	
# # x = memoryview(bytes(5)) 	memoryview


# #! Text Type: str
# a = "String"
# name = "Mehedi Hasan"
# country = "Bangladesh"
# print(a, name, country)

# #! Numeric Types

# # int Integer
# age = 23
# years = 2026
# number = -10
# print(number)

# # float
# price = 20.05
# height = 5.6
# print(price)

# # conplex
# # Complex Number সংরক্ষণ করে। এখানে j imaginary অংশ নির্দেশ করে।


# d = 1j
# number = 5 + 3j
# print(number)

# #! Sequence Types

# # list
# # একাধিক Data একসঙ্গে রাখা যায়। List পরিবর্তন করা যায় (Mutable)।

# fruits = ["apple", "banana", "cherry"]
# print(fruits)
# print(fruits[1])

# # tuple
# # List-এর মতো একাধিক Data রাখা যায়, কিন্তু তৈরি করার পর এর Data পরিবর্তন করা যায় না (Immutable)।

# fruits = ("apple", "banana", "cherry")

# print(fruits)
# print(fruits[1])

# # range
# # নির্দিষ্ট সংখ্যক Integer তৈরি করতে ব্যবহার হয়। সাধারণত Loop-এর কাজে বেশি ব্যবহার করা হয়।

# number = range(6)
# print(list(number))


# #! Mapping Type: dict
# # dict মানে Dictionary।
# # এখানে Data Key : Value আকারে সংরক্ষণ করা হয়।

# person = {
#     "name": "John",
#     "age": 36,
#     "country": "Bangladesh"
# }

# print(person["name"])
# print(person["age"])


# #! Set Types
# # set
# # একাধিক Data রাখা যায়, কিন্তু Duplicate Value রাখা যায় না।

# fruits = {"apple", "banana", "cherry", "apple"}
# print(fruits)




# # frozenset
# # এটিও Set-এর মতো, কিন্তু এর Data পরিবর্তন করা যায় না।

# fruits = frozenset({"apple", "banana", "cherry"})
# print(fruits)


# #! Boolean Type: bool
# is_active = True
# is_admin = False

# print(is_active)
# print(is_admin)

# #! Binary Types
# #Binary Data নিয়ে কাজ করার জন্য এই Data Types ব্যবহার হয়।


# # bytes
# # Binary Data সংরক্ষণ করে। এটি Immutable।

# data = b"Hello"
# print(data)


# #* bytearray
# # bytes-এর মতো, কিন্তু এর Data পরিবর্তন করা যায়।

# # data = bytearray(10)
# # print(data)

# # data1 = bytearray(10)
# # print(data1.hex())

# # data2 = bytearray(80)
# # print(''.join(f'\\x{b:02x}' for b in data2))

# # data3 = bytearray("hacker", "utf-8")
# # print(''.join(f'\\x{b:02x}' for b in data3))


# # malware = "\x68\x61\x63\x6b\x65\x72"
# # print("malware")


# # memoryview
# # Memory-এর Binary Data সরাসরি Access করতে সাহায্য করে, সাধারণত নতুন করে Data Copy না করে।
# data = memoryview(bytes(5))

# print(data)

# #! None Type: NoneType

# username = None

# if username is None:
#     print("Username not provided")





