""" A peak element is an element that is strictly greater than its neighbors.

Given a 0-indexed integer array nums, find a peak element, and return its index. If the array contains multiple peaks, return the index to any of the peaks.

You may imagine that nums[-1] = nums[n] = -∞. In other words, an element is always considered to be strictly greater than a neighbor that is outside the array.

You must write an algorithm that runs in O(log n) time."""

class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        max=nums[0]
        max_index = 0 
        size=len(nums)

        for i in range (1,len(nums)) :

            if nums[i] > max :
                max=nums[i]
                max_index=i
        
        return max_index



""" NOTE THAT THIS SOLUTION HAS 0(N) TIME COMPLEXITY .but tehe question asks for O(log n) time complexity. So we can use binary search to find the peak element in O(log n) time complexity."""