# class bikes:
#     def perf(self):
#         print("gt","650cc",15,4)
# gt=bikes()
# duke=bikes()
# gt.perf()
# duke.perf()

# class bikes:
#     def __init__(self,name,cc,m,cost):
#         self.name = name
#         self.cc = cc
#         self.m = m
#         self.cost = cost
#     def performance(self):
#         print("abt bikes:",self.name,self.cc,self.m,self.cost)
# gt=bikes("GT",650,12,4)
# duke=bikes("duke",390,30,2)
# gt.perf()
# duke.perf()

# class cars:
#     wheels=4
#     def __init__(self,mil,car):
#         self.mil=mil
#         self.car=car
#     def get_mil(self):
#         return c1.mil
#     def set_mil(self):
#         c1.mil=12
#     @staticmethod
#     def info():
#         print("hi hello")
#     @classmethod
#     def infor(cls):
#         return cls.wheels
# print(cars.infor())
# c1=cars(10,"BMW")
# c2=cars(15,"audi")
# c1.wheels=9
# print(c1.mil)
# print(c1.wheels)
# print(c2.wheels)
# print(c1.get_mil())
# print(c1.set_mil())
# print(c1.mil)
# print(c2.mil)

#duct#
# class pycharm:
#     def execute(self):
#         print("compiling")
#         print("running")
# class myeditor:
#     def execute(self):
#         print("debugging")
#         print("printing error")
#         print("compiling")
#         print("running")
# class laptop:
#     def code(self,ide):
#         ide.execute()
# ide=pycharm()
# lap1=laptop()
# lap1.code(ide)

#operator#  
# a=4
# b=6
# print(a+b)
# print(int.__add__(a,b))

# class student:
#     def __init__(self,m1,m2):
#         self.m1=m1
#         self.m2=m2
#     def __add__(self,other):
#         m1=self.m1+other.m1
#         m2=self.m2+other.m2
#         s3=student(m1,m2)
#         return s3
#     def __gt__(self,other):
#         r1=self.m1+self.m2
#         r2=other.m1+other.m2
#         if r1>r2:
#             return True
#         else:
#             return False
# s1=student(59,65)
# s2=student(67,85)
# s3=s1+s2
# print(s3.m1)
# print(s3.m2)
# if s1>s2:
#     print("s1 is having more marks then s2")
# else:
#     print("s2 is having more marks then s1")

#method overloading#
# class math:
#     def add(self,a=0,b=0,c=0):
#         return a+b+c
# m=math()
# print(m.add(1,2))
# print(m.add(1,2,3))
# print(m.add())

#inheritence-single-level#
# class Animal:
#     def sound(self):
#         return "Animals make different sounds"
# class Dog(Animal):
#     def s(self):
#         return "dog barks"
# d=Dog()
# print(d.sound())
# print(d.s())

#multiple inheritence#
# class engine:
#     def engine_info(self):
#         return "this is an engine"
# class wheels:
#     def wheels_info(self):
#         return "car has 4 wheels"
# class car(engine,wheels):
#     def car_info(self):
#         return "this a car"  
# c=car()
# print(c.engine_info())
# print(c.wheels_info())
# print(c.car_info())

#multilevel-inheritence#
# class Animal:
#     def species(self):
#         return "this is an animal"
# class Mammal(Animal):
#     def category(self):
#         return "this is a mammal"
# class Human(Mammal):
#     def speak(self):
#         return "humans can speak"
# h=Human()
# print(h.species())
# print(h.category())
# print(h.speak())
        
#hierarchial-inheritence#
# class vehicle:
#     def fuel_type(self):
#         return "vehicles can use petrol,disel and LPG"
# class car(vehicle):
#     def type(self):
#         return "car is a 4-wheeler"
# class bike(vehicle):
#     def type(self):
#         return "bike is a 2 wheeler"
# c=car()
# b=bike()
# print(c.fuel_type())
# print(c.type())
# print(b.type())

#hybrid-inheritence#
# class A:
#     def display(self):
#         print("display from A class")
# class B(A):
#     def display(self):
#         print("display from B class")
# class c:
#     def show(self):
#         print("hi from C class")
# class D(B,c):
#     def display(self):
#         print("Display from d class")
# d1=D()
# d1.display()
# d1.show()
# print(D.mro())

#abstraction#
#hiding -1 init,1abst#

#linear search#.#
# arr=[7,6,5,4,3,2,1]
# key=2
# for i in range(len(arr)):
#     if (arr[i]==key):
#         print("ele at index:",i)
#         break
#     print("element found")
# else:
#     print("element not found")

# def search(list1,key):
#     for i in range(len(list1)):
#         if key==list1[i]:
#             print("key found at index:",i)
#             break
#         else:
#             print("key not found")
# list1=[2,4,5,6,1,7,8,9,11]
# key=int(input("enter the key:"))
# search(list1,key)

#binary search#
# nums=[1, 3, 5, 7, 9]
# target = 5
# low,high = 0, len(nums)-1
# result=-1
# while low <=high:
#     mid=(low+high)//2
#     if nums[mid]==target:
#         result=mid
#         break
#     elif nums[mid]<target:
#         low=mid+1
#     else:
#         high=mid-1
# print(result)

#1st occurence#
# def binary_search(list1,n,target):
#     low=0
#     high=n-1
#     result=-1
#     while(low<=high):
#         mid=(low+high)//2
#         if target==list1[mid]:
#             result=mid
#             high=mid-1
#         elif target<list1[mid]:
#             high=mid-1
#         else:
#             low=mid+1
#     return result
# list1=[1,2,2,4,4,5]
# target=4
# n=len(list1)-1
# print(binary_search(list1,n,target))

#last occurrence#
# def binary_search(list1,n,target):
#     low=0
#     high=n-1
#     result=-1
#     while(low<=high):
#         mid=(low+high)//2
#         if target==list1[mid]:
#             result=mid
#             low=mid+1
#         elif target<list1[mid]:
#             high=mid-1
#         else:
#             low=mid+1
#     return result
# list1=[1,2,2,4,4,5]
# target=4
# n=len(list1)-1
# print(binary_search(list1,n,target))

#rotated sorted array#
# nums=[4,5,6,7,1,2]
# low,high=0,len(nums)-1
# while low<high:
#     mid=(low+high)//2
#     if nums[mid]>nums[high]:
#         low=mid+1
#     else:
#         high=mid
# print(nums[low])

#peak element#
# nums=[1, 2, 3, 5, 1]
# low, high=0, len(nums)-1
# while low < high:
#     mid = (low+high)//2
#     if nums[mid]<nums[mid+1]:
#         low=mid+1
#     else:
#         high=mid
# print(nums[low])
    
#sqaure root#
# n=16
# low, high=0,n
# result=0
# while low<=high:
#     mid=(low+high)//2
#     if mid*mid<=n:
#         result=mid
#         low=mid+1
#     else:
#         high=mid-1
# print(result)


        
    
        

