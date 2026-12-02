# student1={
#     "name ":"shakil",     # key:value
#     "student ":"PrSTU",
#     "Roll ":"09",
# }
# print(student1)
# print("\n")

# info={
#     "name ":"shakil",
#     "id ":"09",
# }
# print(info)
# print("\n")

student={
    "name ":"shakil",
    "subjects":{
        "chem":95,
        "phy":(52,64,78),
        "math":[95,85,65],
    }
}
# print(student["subjects"])
# print(student["subjects"]["chem"])
# print("\n")

# print(student.keys())
# print("\n")

# print(list(student.keys())) # type casting
# print("\n")

# print(list(student.values())) 
# print("\n")

# print(list(student.items())) 
# print("\n")

# pair=list(student.items())
# print(pair[0]) 
# print("\n")

# #print(student["name"])  # vul key dile erorr dibe jeta beshi somossa 
# print(student.get("name"))  # vul key dile none dibe jeta programming jonno valo 
# print("\n")

student.update({"city":"dhaka"})
print(student)
## or 2nd process
# new_dict={"city":"dhaka"}
# student.update(new_dict)
# print(student)


'''
========================================
        PYTHON DICTIONARY NOTE
========================================

Dictionary কী?
Dictionary হলো Python-এর একটি data structure,
যেখানে Data Key-Value Pair আকারে রাখা হয়।

Example:
student = {
    "name": "Shakil",
    "age": 22,
    "department": "CSE"
}

এখানে:
"name" হলো Key
"Shakil" হলো Value

Dictionary-এর বৈশিষ্ট্য:
1. Data Key-Value Pair আকারে থাকে।
2. Dictionary পরিবর্তন করা যায় (Mutable)।
3. Key অবশ্যই Unique হতে হবে।
4. Value Duplicate হতে পারে।
5. Key দিয়ে Value Access করা হয়।


========================================
      IMPORTANT DICTIONARY METHODS
========================================

1. get(key)

কাজ:
নির্দিষ্ট Key-এর Value বের করে।
Key না থাকলে সাধারণত None return করে।

Example:
d = {"name": "Shakil", "age": 22}
print(d.get("name"))
print(d.get("city"))

Output:
Shakil
None


2. keys()

কাজ:
Dictionary-এর সব Key return করে।

Example:
d = {"name": "Shakil", "age": 22}
print(d.keys())

Output:
dict_keys(['name', 'age'])


3. values()

কাজ:
Dictionary-এর সব Value return করে।

Example:
d = {"name": "Shakil", "age": 22}
print(d.values())

Output:
dict_values(['Shakil', 22])


4. items()

কাজ:
সব Key-Value Pair-কে Pair আকারে return করে।

Example:
d = {"name": "Shakil", "age": 22}
print(d.items())

Output:
dict_items([('name', 'Shakil'), ('age', 22)])


5. update()

কাজ:
নতুন Key-Value যোগ করে অথবা
আগের Value পরিবর্তন করে।

Example:
d = {"name": "Shakil", "age": 22}
d.update({"age": 23, "city": "Pirojpur"})
print(d)

Output:
{'name': 'Shakil', 'age': 23, 'city': 'Pirojpur'}


6. pop(key)

কাজ:
নির্দিষ্ট Key মুছে দেয় এবং
সেই Key-এর Value return করে।

Example:
d = {"name": "Shakil", "age": 22}
x = d.pop("age")
print(x)
print(d)

Output:
22
{'name': 'Shakil'}


7. popitem()

কাজ:
Dictionary-এর সর্বশেষ Key-Value Pair মুছে
সেটি return করে।

Example:
d = {"name": "Shakil", "age": 22}
print(d.popitem())
print(d)

Output:
('age', 22)
{'name': 'Shakil'}


8. setdefault(key, default)

কাজ:
Key থাকলে তার Value return করে।
Key না থাকলে Default Value-সহ
নতুন Key যোগ করে।

Example:
d = {"name": "Shakil"}
print(d.setdefault("age", 22))
print(d)

Output:
22
{'name': 'Shakil', 'age': 22}


9. copy()

কাজ:
Dictionary-এর একটি Shallow Copy তৈরি করে।

Example:
d = {"name": "Shakil", "age": 22}
new_d = d.copy()
new_d["age"] = 23

print(d)
print(new_d)

Output:
{'name': 'Shakil', 'age': 22}
{'name': 'Shakil', 'age': 23}


10. clear()

কাজ:
Dictionary-এর সব Key-Value মুছে দেয়।

Example:
d = {"name": "Shakil", "age": 22}
d.clear()
print(d)

Output:
{}


========================================
       DICTIONARY ACCESS & UPDATE
========================================

11. Access Value Using Key

Example:
d = {"name": "Shakil", "age": 22}
print(d["name"])

Output:
Shakil


12. Add New Key-Value

Example:
d = {"name": "Shakil"}
d["age"] = 22
print(d)

Output:
{'name': 'Shakil', 'age': 22}


13. Update Existing Value

Example:
d = {"name": "Shakil", "age": 22}
d["age"] = 23
print(d)

Output:
{'name': 'Shakil', 'age': 23}


14. Delete Using del

Example:
d = {"name": "Shakil", "age": 22}
del d["age"]
print(d)

Output:
{'name': 'Shakil'}


15. Check Key Using in

Example:
d = {"name": "Shakil", "age": 22}
print("name" in d)
print("city" in d)

Output:
True
False

Note:
in Operator Dictionary-এর Key Check করে,
Value নয়।


========================================
      IMPORTANT BUILT-IN FUNCTIONS
========================================

16. len(dictionary)

কাজ:
মোট Key-Value Pair-এর সংখ্যা বের করে।

Example:
d = {"a": 10, "b": 20, "c": 30}
print(len(d))

Output:
3


17. sorted(dictionary)

কাজ:
Key-গুলো সাজিয়ে একটি List return করে।

Example:
d = {"c": 30, "a": 10, "b": 20}
print(sorted(d))

Output:
['a', 'b', 'c']


18. dict()

কাজ:
Dictionary তৈরি বা অন্য উপযুক্ত
Key-Value Iterable থেকে Dictionary তৈরি করে।

Example:
d = dict(name="Shakil", age=22)
print(d)

Output:
{'name': 'Shakil', 'age': 22}


19. max(dictionary)

কাজ:
Key-গুলোর মধ্যে সর্বোচ্চ Key return করে।

Example:
d = {10: "A", 30: "B", 20: "C"}
print(max(d))

Output:
30


20. min(dictionary)

কাজ:
Key-গুলোর মধ্যে সর্বনিম্ন Key return করে।

Example:
d = {10: "A", 30: "B", 20: "C"}
print(min(d))

Output:
10


========================================
       DICTIONARY LOOP
========================================

21. Loop Through Keys

Example:
d = {"a": 10, "b": 20}

for key in d:
    print(key)

Output:
a
b


22. Loop Through Values

Example:
d = {"a": 10, "b": 20}

for value in d.values():
    print(value)

Output:
10
20


23. Loop Through Key-Value Pairs

Example:
d = {"a": 10, "b": 20}

for key, value in d.items():
    print(key, value)

Output:
a 10
b 20


========================================
       IMPORTANT REMINDERS
========================================

1. Dictionary-তে Data Key-Value Pair আকারে থাকে।
2. Key Unique হতে হবে।
3. get() Key না থাকলে None দিতে পারে।
4. pop() নির্দিষ্ট Key মুছে দেয়।
5. popitem() সর্বশেষ Pair মুছে দেয়।
6. update() Data যোগ বা Update করে।
7. keys(), values(), items() View Object return করে।
8. Dictionary-তে in Operator Key Check করে।
9. sorted(dictionary) Key-গুলোর একটি List দেয়।
10. Dictionary Mutable, তাই পরিবর্তন করা যায়।

========================================
'''