#length of longest pallindrome#

#s="abba"
#m=0
#for c in range(len(s)):
    #l,r=c,c
    #while l>=0 and r<len(s) and s[l]==s[r]:
        #m=max(m,r-l+1)
        #l-=1
        #r+=1
    #l,r=c,c+1
    #while l>=0 and r<len(s) and s[l]==s[r]:
        #m=max(m,r-l+1)
        #l-=1
        #r+=1
#print(m)
#def qwer():
    #print("hi")
    
#def qwer(x,y):
  #  print("hi",x,y)
#qwer(10,20)

#def qwer():
 #      print("hi")
#def asd():
 #   print("hello")
  #  qwer()
#qwer()
#print(2)
#asd()
#qwer()

#def qwer(y,z,*x):
 #   print(x,"hey",y,z)
#qwer(3,5,6,1,2,8)

#def qwer(x):
 #   print(x,"hi")
  #  return 30
#c=qwer(10) +600
#print(c)

#def qwer(x):
 #   if(x==6):
  #      return
 #   print(x)
  #  qwer(x+1)
#qwer(1)

#def square(n):
 #   return n*n
#n=int(input())
#result=square(n)
#print(result)

#s=lambda n:n*n
#n=int(input())
#res=s(n)
#print(res)

#f=lambda a,b:a+b
#n=int(input())
#m=int(input())
#result=f(n,m)
#print(result)

#using lambda#
# def even(n):
#     return n%2==0
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(even,nums))
# print(evens)

# #without lambda#
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# print(evens)

#with lambda#
# def update(n):
#     return n*2
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(update,evens))
# print(doubles)

#without lambda#
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(lambda n:n*2,evens))
# print(doubles)

#without lambda#
# from functools import reduce
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(lambda n:n*2,evens))
# num=reduce(lambda a,b:a+b,doubles)
# print(doubles)
# print(num)

#1#
# square = lambda x: x * x
# print(square(2))

#2#
# cube = lambda x:x*x*x
# print(cube(3))

#3#
# def odd(n):
#     return n%3==0
# nums=[1,2,3,4,5,6,7,8,9]
# odd=list(filter(odd,nums))
# print(odd)

#afternoon#
#1#
# def nums(n):
#       if n==0:
#             return
#       print(n,end=" ")
#       nums(n-1)
# n=int(input())
# nums(n) 

#2#
# def nums(n):
#       if n==0:
#             return
#       nums(n-1)
#       print(n,end=" ")
# n=int(input())
# nums(n) 

 #3#
# def nums(n):
#       if n==0:
#             return
#       print(n,end=" ")
#       nums(n-1)
#       if n!=1:
#             print(n,end=" ")
# n=int(input())
# nums(n) 
 
#4#    
# num=int(input("enter a number:"))
# fact=1
# for i in range(1,num+1):
#       fact=fact*i
# print("factorial of num",num,"is",fact)

#5#
# def rev_num(n,rev=0):
#       if n==0:
#             return rev
#       return rev_num(n//10,rev*10+n%10)
# num=int(input())
# print(rev_num(num))

#6#
# def is_palindrome(n,rev=0,temp=None):
#       if temp is None:
#             temp=n
#       if n==0:
#             return temp==rev
#       return is_palindrome(n//10,rev*10+n%10,temp)
# num=int(input())
# print(is_palindrome(num))

#7#
# i=int(input("enter number:"))
# n=int(input())
# if i*i==n:
#       print("perfect square")
# else:
#       print("not perfect square")
      
#8#check given input is power of two or not...#
# def p(a,b):
#     if b==0:
#         return 1
#     return a* p(a,b-1)
# a,b=map(int,input().split())
# print(p(a,b))

#reduce number to 1 -geeksforgeeks#
# def fun(n):
#       if n==1:
#             return 0
#       elif n%2==0:
#             return 1+fun(n//2)
#       else:
#             return 1+min(fun(n-1),fun(n+1))
# n=int(input("enter the num: "))
# print(fun(n))

#def qwer():
 #   print("hi")


#def say_hello():
    #print("Hello!")
#say_hello() 


#def qwer():
    #return 10
#qwer()


#def qwer():
 #   print("hi")
#def asd():
 #   print("hello")  
#asd()
#qwer()


# def qwer():
#    print("hi")
# def asd():
#     print("hello")
#     qwer()
# qwer()
# print(2)
# asd()
# qwer()

# def update(n):
#     return n*2
# nums=[1,2,3,4,5,6,7,8,9]
# evens=list(filter(lambda n:n%2==0,nums))
# doubles=list(map(update,evens))
# print(doubles)

