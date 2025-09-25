#age#
# age=int(input("enter age"))
# if age>=18:
#     print("you're allowed")
#     if age>=75:
#         print("risk for your life")
#     elif age>=45:
#         print("might get panic attack")
#     elif age>=25:
#         print("sit simply")
#     else:
#         print("don't scream")
# else:
#     print("you're not allowed")

#break and continue statements#
# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%i==0:
#         flag+=1
#         if flag==0:
#             print(" prime")
#             break
# else:
#     print("not prime")


# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%i==0:
#         print(" prime")
#     else:
#         print("not prime")


# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%i==0:
#          print(" prime")
#          break
# else:
#     print("not prime")

#fizzbuzz#
# num=int(input("enter a number:"))
# if num%3==0 and num%5==0:
#     print("fizzbuzz:")
# elif num%5==0:
#     print("buzz")
# elif num%3==0:
#     print("fizz")

#even or odd#
# num=int(input("enter a number:"))
# if num%2==0:
#     print("even")
# else:
#     print("odd")

#gcd#
# a,b,c=map(int,input("enter 3 numbers:").split())
# if a>b and a>c:
#     print("a is greater:",a)
# elif b>c:
#     print("b is greater:",b)
# else:
#     print("c is greater:",c)

#sum#
# n=int(input("enter a number:"))
# sum=0
# while n!=0:
#     d=n%10
#     sum=sum+d
#     n=n//10
# print(sum)

#count
# n=int(input("enter a number:"))
# count=0
# while n!=0:
#     count+=1
#     n=n//10
# print(count)

#reverse
# n=int(input("enter a number:"))
# rev=0
# while n!=0:
#     d=n%10
#     rev=rev*10+d
#     n=n//10
# print(rev)

#buzz#
# num=int(input("enter a number:"))
# if num%7==0 or num%10==7:
#     print("buzz:")
# else:
#     print("not buzz:")

#prime number#
# n=int(input("enter a number:"))
# for i in range(2,n):
#     if n%i==0:
#         print(" prime")
#     else:
#          print("not prime")

#limak,bob#
# limak,bob=map(int,input().split())
# year=0
# while limak<=bob:
#     limak*=3
#     year+=1

#Googly Prime#
# n = int(input("Enter a number: "))
# def prime(x): return x > 1 and all(x % i for i in range(2, int(x**0.5)+1))
# rev = int(str(n)[::-1])
# if prime(n) and prime(rev): print("Googly Prime")
# else: print("Not Googly Prime")

#weight#
# w=int(input("enter weight"))
# if w>2 and w%2==0:
#       x=w//2
#       if x%2==0:
#           print(x,x)
#       else:
#           print(x-1,x+1)
# else:
#     print("no")

# E-frnd's position#
# x=int(input("enter frnd's position:"))
# if x%5==0:
#       print(x//5)
# else:
#     print(x//5+1)

# n=int(input("enter a number:"))
# n1=n//10
# n2=n%10
# if n1==n2:
#     print("yes")
# else:
#     print("no")

# for i in range(50,101,2):
#     print(i,end=" ")

# for i in range(50,101):
#     if i%2==0:
#         print(i,end=" ")

#googly or not#
# n=int(input("enter the number:"))
# sum=0
# while n:
#     d=n%10
#     sum=sum+d
#     n=n//10
# flag=0
# for i in range(2,sum):
#     if sum%i==0:
#         flag+=1
# if flag==0:
#     print("googly")
# else:
#     print("not googly")

