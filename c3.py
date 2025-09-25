#my_array = [10, 324, 45, 90, 9808]
#largest_element = max(my_array)
#print(f"The largest element is: {largest_element}")

# def find_second_largest_sorted(arr):
#     if len(arr) < 2:
#         return "Array must contain at least two elements."
    
#     sorted_arr = sorted(arr)
#     return sorted_arr[-2]

# Example usage
# my_array = [10, 5, 8, 20, 15]
# second_largest = find_second_largest_sorted(my_array)
# print(f"The second largest element is: {second_largest}") 

#class Solution:
# def runningSum(self, nums: List[int]) -> List[int]:
#         for i in range(1,len(nums)):
#             nums[i]=nums[i]+nums[i-1]
#         return nums

# l=[1,-1,1,-1,-1,1,1,1]
# police = 0
# unsolved = 0  
# for i in l:
#     if i == -1:  
#         if police> 0:  
#             police -= 1  
#         else:
#             unsolved += 1  
#     else:
#         police += i
#print(unsolved)

