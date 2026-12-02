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

"""
# ==========================================
# PYTHON STRING METHODS - REVISION NOTES
# ==========================================

text = "hello PYTHON programming"

# 1. upper() - সব অক্ষর বড় হাতের করে
print(text.upper())

# 2. lower() - সব অক্ষর ছোট হাতের করে
print(text.lower())

# 3. capitalize() - প্রথম অক্ষর বড়, বাকিগুলো ছোট করে
print(text.capitalize())

# 4. title() - প্রতিটি শব্দের প্রথম অক্ষর বড় করে
print(text.title())


# ==========================================
# WHITESPACE REMOVAL
# ==========================================

text = "   Hello Python   "

# 5. strip() - শুরু ও শেষের whitespace সরায়
print(text.strip())

# 6. lstrip() - বাম পাশের whitespace সরায়
print(text.lstrip())

# 7. rstrip() - ডান পাশের whitespace সরায়
print(text.rstrip())


# ==========================================
# SEARCH AND REPLACE
# ==========================================

text = "banana"

# 8. replace() - নির্দিষ্ট অংশ পরিবর্তন করে
print(text.replace("a", "o"))

# 9. find() - প্রথম occurrence-এর index দেয়
# না পেলে -1 দেয়
print(text.find("n"))
print(text.find("z"))

# 10. index() - index দেয়
# না পেলে ValueError হয়
print(text.index("n"))

# 11. count() - নির্দিষ্ট অংশ কতবার আছে গণনা করে
print(text.count("a"))


# ==========================================
# START AND END CHECK
# ==========================================

text = "python.py"

# 12. startswith() - নির্দিষ্ট অংশ দিয়ে শুরু কি না
print(text.startswith("python"))

# 13. endswith() - নির্দিষ্ট অংশ দিয়ে শেষ কি না
print(text.endswith(".py"))


# ==========================================
# SPLIT AND JOIN
# ==========================================

text = "I love Python"

# 14. split() - String-কে ভাগ করে List তৈরি করে
words = text.split()
print(words)

# 15. join() - একাধিক String যুক্ত করে নতুন String তৈরি করে
print("-".join(words))


# ==========================================
# STRING VALIDATION
# ==========================================

# 16. isalpha() - সব character alphabetic কি না
print("Python".isalpha())

# 17. isdigit() - সব character digit কি না
print("12345".isdigit())

# 18. isalnum() - সব character letter অথবা digit কি না
print("Python123".isalnum())

# 19. isspace() - সব character whitespace কি না
print("   ".isspace())

# 20. islower() - সব cased letter ছোট হাতের কি না
print("hello".islower())

# 21. isupper() - সব cased letter বড় হাতের কি না
print("HELLO".isupper())

# 22. istitle() - String title case-এ আছে কি না
print("Hello World".istitle())


# ==========================================
# CASE CONVERSION
# ==========================================

text = "PyThOn"

# 23. swapcase() - বড় হাতের অক্ষর ছোট
# এবং ছোট হাতের অক্ষর বড় করে
print(text.swapcase())


# ==========================================
# STRING ALIGNMENT
# ==========================================

text = "Hi"

# 24. center() - মাঝখানে রাখে
print(text.center(6, "-"))

# 25. ljust() - বাম পাশে রাখে
print(text.ljust(6, "-"))

# 26. rjust() - ডান পাশে রাখে
print(text.rjust(6, "-"))


# ==========================================
# REMOVE PREFIX AND SUFFIX
# Python 3.9+
# ==========================================

text = "Python.py"

# 27. removeprefix() - শুরুতে থাকা অংশ সরায়
print(text.removeprefix("Python"))

# 28. removesuffix() - শেষে থাকা অংশ সরায়
print(text.removesuffix(".py"))


# ==========================================
# LENGTH, INDEXING AND SLICING
# ==========================================

text = "Python"

# 29. len() - মোট character সংখ্যা গণনা করে
# এটি built-in function, string method নয়
print(len(text))

# 30. Indexing - নির্দিষ্ট character বের করে
print(text[0])     # প্রথম character
print(text[-1])    # শেষ character

# 31. Slicing - String-এর একটি অংশ বের করে
print(text[0:3])

# 32. Reverse - String উল্টো করে
print(text[::-1])


# ==========================================
# STRING IMMUTABILITY
# ==========================================

text = "hello"

# String-এর character সরাসরি পরিবর্তন করা যায় না
# text[0] = "H"  # TypeError হবে

# নতুন String তৈরি করে পরিবর্তন করা যায়
text = "H" + text[1:]
print(text)
"""