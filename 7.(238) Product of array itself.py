
        Acutal Solution :
class Solution:
  def productExceptSelf(self, nums: list[int]) -> list[int]:

      prefix=[0] * len(nums)
       suffix=[0] * len(nums)
        result=[0] * len(nums)
        product=1

        for i in range(len(nums)) :
            product*=nums[i]
            prefix[i]=product
        product =1
        
        for j in range(len(nums)-1,-1,-1) :
            product*=nums[j]
            suffix[j]=product
        
        result[0] = suffix[1]
        result[len(nums)-1] = prefix[len(nums)-2]

        for z in range(1,len(nums)-1) :
            result[z] = prefix[z-1] * suffix[z+1]
        
        return result 

        
         """ the time xomplexity for this solution is O(N) and the space complexity 
         is also O(N) because we are using two extra arrays to store the prefix 
         and suffix products. This approach avoids the nested loop and calculates 
         the product of all elements except self in linear time.












""" This problem was often paypal interviews 
 so the first first solution that was that was approach Where I used to
   do nested loop and I just ignore the index to you know Calculating the 
   product I just ignore the index value and then went on to calculate the 
     of other elements The time complexity for this solution 
 that I used in brute flows is N Square"""

"""
 class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        result =[]
        
    

        for i in range(len(nums)) :
            product =1


            
            for j in range(len(nums)) :

                if i!=j :
                    product*=nums[j]

            result.append(product)
            

        
        return result 
        """

