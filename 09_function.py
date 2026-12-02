# # 1 
# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     f=n*fact(n-1)
#     return f
# n=int(input("Enter the number:"))
# print(f"The factorial of the number {n} is {fact(n)}")

## 2
# def max(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     else:
#         return c
# a=int(input("Enter the number a:"))
# b=int(input("Enter the number b:"))
# c=int(input("Enter the number c:"))
# m=max(a,b,c)
# print(f"The maximum number from {a},{b},{c} is {m}")


## 3
# def CtoF(n):
#     f = (n * 9) / 5 + 32
#     return f
# print(f"26°C = {round(CtoF(26), 2)}°F")


## 4
# # end="" prevent the going to next line in the print() function 
# print("a")
# print("b")
# print("c",end="")
# print("d",end="")


## 5
# def sum(n):
#     if(n==1):
#         return 1
#     s=sum(n-1)+n
#     return s
# n=int(input("Enter the Number:"))
# print(f"The sum of {n} is {sum(n)}")


## 6
# def starprint(n):
#     if(n==0):
#         return
#     print("*" * n)
#     starprint(n-1)
# starprint(5)


## 7
# def inchtoCms(n):
#     f=n*2.94
#     return f
# print(f"The inch to cms value is {inchtoCms(10)}")


## 8
# def malTable(n):
#     for i in range(1,11):
#         print(f"{i} x {n} = {i*n}")
# malTable(5)


## 9
def rem(l, word):
    n = [] 
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n
l = ["Harry", "Rohan", "Shubham", "an"]
print(rem(l, "an"))