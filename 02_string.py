# str="shakil"
# print(len(str))

# print(str[0])
# str1="I am a student of PrSTU"
# print(len(str1))
# print(str1[:42])

# s = "shakil Ahmed"  
# print(s.endswith("ed"))

# s = "Shakil Ahmed"  
# print(s.capitalize())

# s = "Shakil Ahmed"  
# print(s.replace('a','t'))

# s = "Shakil Ahmed"  
# print(s.find('k'))

# s = "Shakil Ahmeaaad"  
# print(s.count('a'))


num_str = input("Enter a decimal number (e.g., 45.75): ")

# ১. দশমিক চিহ্ন (.) ধরে লেখাকে দুই ভাগে ভাগ করা
parts = num_str.split('.')

# ২. প্রথম ভাগকে (পূর্ণসংখ্যা) integer-এ রূপান্তর করা
integer_part = int(parts[0])

# ৩. দ্বিতীয় ভাগের (দশমিকের পর) সামনে একটি দশমিক (.) যোগ করা
fractional_part = "." + parts[1]

# ৪. আউটপুট প্রিন্ট করা
print("integer part -", integer_part)
print("fractional part -", fractional_part)


