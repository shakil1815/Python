##Tuple--immutable mane idx access kora jay but idx ey giye update kora jay na
tp = (4,)
print(type(tp))

tp1=() #empty tuple
print(type(tp1))

tp2 = (1,1,1,3,3,2,3,4,5)
print(tp2)

print(tp2.index(2))

print(tp2.count(3))

'''
========================================
          PYTHON TUPLE NOTE
========================================

Tuple কী?
Tuple হলো Python-এর একটি data structure,
যেখানে একাধিক value রাখা যায়।

Tuple-এর বৈশিষ্ট্য:
1. Ordered: Element-এর order বজায় থাকে।
2. Immutable: তৈরি করার পর element পরিবর্তন করা যায় না।
3. Duplicate values রাখা যায়।
4. Index 0 থেকে শুরু হয়।
5. বিভিন্ন data type-এর value রাখা যায়।

Example:
t = (10, 20, 30, 20, "Shakil")


========================================
       IMPORTANT TUPLE METHODS
========================================

1. count(value)

কাজ:
Tuple-এর মধ্যে কোনো value কতবার আছে তা গণনা করে।

Example:
t = (10, 20, 10, 30, 10)
print(t.count(10))

Output:
3


2. index(value)

কাজ:
কোনো value-এর প্রথম occurrence-এর Index return করে।

Example:
t = (10, 20, 30, 20)
print(t.index(20))

Output:
1

Note:
একই value একাধিকবার থাকলে প্রথম Index দেয়।
Value না থাকলে ValueError হয়।


========================================
     IMPORTANT BUILT-IN FUNCTIONS
========================================

3. len(tuple)

কাজ:
Tuple-এ মোট কতটি element আছে তা বের করে।

Example:
t = (10, 20, 30, 40)
print(len(t))

Output:
4


4. max(tuple)

কাজ:
Tuple-এর সর্বোচ্চ value বের করে।

Example:
t = (10, 50, 20, 30)
print(max(t))

Output:
50


5. min(tuple)

কাজ:
Tuple-এর সর্বনিম্ন value বের করে।

Example:
t = (10, 50, 20, 30)
print(min(t))

Output:
10


6. sum(tuple)

কাজ:
Tuple-এর সব সংখ্যার যোগফল বের করে।

Example:
t = (10, 20, 30)
print(sum(t))

Output:
60


7. sorted(tuple)

কাজ:
Tuple-এর element সাজিয়ে একটি নতুন List return করে।
মূল Tuple পরিবর্তন হয় না।

Example:
t = (40, 10, 30, 20)
print(sorted(t))

Output:
[10, 20, 30, 40]


8. tuple(iterable)

কাজ:
কোনো iterable-কে Tuple-এ রূপান্তর করে।

Example:
a = [10, 20, 30]
t = tuple(a)
print(t)

Output:
(10, 20, 30)


9. any(tuple)

কাজ:
অন্তত একটি element True হলে True return করে।

Example:
t = (0, False, 5)
print(any(t))

Output:
True


10. all(tuple)

কাজ:
সব element True হলে True return করে।

Example:
t = (1, 2, 3)
print(all(t))

Output:
True


========================================
       TUPLE INDEXING & SLICING
========================================

11. Positive Indexing

কাজ:
সামনের দিক থেকে element access করা।

Example:
t = (10, 20, 30, 40)
print(t[0])
print(t[2])

Output:
10
30


12. Negative Indexing

কাজ:
পেছনের দিক থেকে element access করা।

Example:
t = (10, 20, 30, 40)
print(t[-1])
print(t[-2])

Output:
40
30


13. Slicing

কাজ:
Tuple-এর নির্দিষ্ট অংশ বের করা।

Example:
t = (10, 20, 30, 40, 50)
print(t[1:4])

Output:
(20, 30, 40)


========================================
       SINGLE ELEMENT TUPLE
========================================

একটি element-এর Tuple তৈরি করতে
শেষে comma দিতে হয়।

Correct:
t = (10,)
print(type(t))

Output:
<class 'tuple'>

Incorrect:
t = (10)
print(type(t))

Output:
<class 'int'>


========================================
       TUPLE UNPACKING
========================================

Tuple-এর element আলাদা variable-এ রাখা যায়।

Example:
t = (10, 20, 30)
a, b, c = t

print(a)
print(b)
print(c)

Output:
10
20
30


========================================
       IMPORTANT REMINDERS
========================================

1. Tuple Immutable, তাই element সরাসরি
   পরিবর্তন বা মুছে ফেলা যায় না।

2. Tuple-এর মাত্র দুটি built-in method:
   count() এবং index()।

3. len(), max(), min(), sum(), sorted(),
   any(), all() হলো Built-in Functions।

4. Tuple-এর element access করতে Index ব্যবহার করো।

5. Tuple-এর মধ্যে List থাকলে সেই List-এর
   element পরিবর্তন করা সম্ভব; তবে Tuple-এর
   নিজস্ব element reference পরিবর্তন হয় না।

6. Tuple তৈরি করতে সাধারণত () ব্যবহার করা হয়।
   তবে comma-ই Tuple তৈরির মূল বিষয়।

========================================
'''