#list--mutable mane idx access kore and update kora jay  
list =["shakil",86,'a',7.2]
print(list)
print(type(list))
print("\n")

# num = [8]
# print(num) 
# list.append("ahmed")
# print(type(num))
# print(len(list))
# print(list)

# #List slicing :
# print(list[:3])
# print(list[1:])
# print(list[1:5])
# print("Negative slicing: ",list[-5:-2])

# l = ['b','a','c','e','d']
# l.sort()
# print(l)
# l.sort(reverse=True)
# print(l)

# l.reverse();
# print(l)

# l.insert(2,5)  ##list.insert(idx,element)
# print(l)

# ls = [2,1,3,1]
# ls.remove(1)
# print(ls)
# ls.pop(0)
# print(ls)

## Quesion- 1
# movie=[]
# mov1=input("enter 1st movie: ")
# mov2=input("enter 2nd movie: ")
# mov3=input("enter 3rd movie: ")
# movie.append(mov1)
# movie.append(mov2)
# movie.append(mov3)
# print(movie)

## Question-1 alternative
# movie=[]
# movie.append(input("Enter 1st Movie: "))
# movie.append(input("Enter 2nd Movie: "))
# movie.append(input("Enter 3rd Movie: "))
# print(movie)

## Question-2
# list3=['a','b','c','b','a']
# list3_copy=list3.copy()
# list3_copy.reverse()
# if(list3 == list3_copy):
#     print("Plaindrome")
# else:
#     print("Not plaindrome")

'''
========================================
       PYTHON LIST METHODS NOTE
========================================

1. append(x)
   কাজ: List-এর শেষে একটি element যোগ করে।

   Example:
   a = [10, 20, 30]
   a.append(40)
   Output: [10, 20, 30, 40]


2. extend(iterable)
   কাজ: অন্য List বা iterable-এর সব element যোগ করে।

   Example:
   a = [1, 2]
   a.extend([3, 4])
   Output: [1, 2, 3, 4]


3. insert(index, value)
   কাজ: নির্দিষ্ট Index-এ element যোগ করে।

   Example:
   a = [10, 20, 40]
   a.insert(2, 30)
   Output: [10, 20, 30, 40]


4. remove(value)
   কাজ: নির্দিষ্ট value-এর প্রথম occurrence মুছে দেয়।

   Example:
   a = [10, 20, 30, 20]
   a.remove(20)
   Output: [10, 30, 20]


5. pop(index)
   কাজ: নির্দিষ্ট Index-এর element মুছে return করে।
   Index না দিলে শেষ element মুছে দেয়।

   Example:
   a = [10, 20, 30]
   x = a.pop()
   Output:
   x = 30
   a = [10, 20]


6. clear()
   কাজ: List-এর সব element মুছে দেয়।

   Example:
   a = [1, 2, 3]
   a.clear()
   Output: []


7. index(value)
   কাজ: কোনো value-এর প্রথম Index return করে।

   Example:
   a = [10, 20, 30, 20]
   print(a.index(20))
   Output: 1


8. count(value)
   কাজ: কোনো value কতবার আছে তা গণনা করে।

   Example:
   a = [10, 20, 10, 30, 10]
   print(a.count(10))
   Output: 3


9. sort()
   কাজ: List-কে ছোট থেকে বড় সাজায়।

   Example:
   a = [4, 1, 3, 2]
   a.sort()
   Output: [1, 2, 3, 4]

   বড় থেকে ছোট সাজাতে:
   a.sort(reverse=True)
   Output: [4, 3, 2, 1]


10. reverse()
    কাজ: List-এর বর্তমান ক্রম উল্টে দেয়।

    Example:
    a = [1, 2, 3, 4]
    a.reverse()
    Output: [4, 3, 2, 1]


11. copy()
    কাজ: List-এর একটি Shallow Copy তৈরি করে।

    Example:
    a = [10, 20, 30]
    b = a.copy()
    b.append(40)

    Output:
    a = [10, 20, 30]
    b = [10, 20, 30, 40]


========================================
       IMPORTANT BUILT-IN FUNCTIONS
========================================

12. len(list)
    কাজ: List-এ মোট কতটি element আছে তা বের করে।

    Example:
    a = [10, 20, 30]
    print(len(a))
    Output: 3


13. max(list)
    কাজ: সর্বোচ্চ value বের করে।

    Example:
    a = [10, 50, 20]
    print(max(a))
    Output: 50


14. min(list)
    কাজ: সর্বনিম্ন value বের করে।

    Example:
    a = [10, 50, 20]
    print(min(a))
    Output: 10


15. sum(list)
    কাজ: সব সংখ্যার যোগফল বের করে।

    Example:
    a = [10, 20, 30]
    print(sum(a))
    Output: 60


========================================
       IMPORTANT REMINDERS
========================================

1. List-এর Index 0 থেকে শুরু হয়।
2. append() একটি element যোগ করে।
3. extend() একাধিক element যোগ করতে পারে।
4. remove() value দিয়ে element মুছে দেয়।
5. pop() element মুছে সেই value return করে।
6. sort() মূল List-কে পরিবর্তন করে।
7. reverse() শুধু বর্তমান ক্রম উল্টে দেয়।
8. index() ও count() List-কে পরিবর্তন করে না।
9. len(), max(), min(), sum() হলো built-in
   functions, List methods নয়।

========================================
'''