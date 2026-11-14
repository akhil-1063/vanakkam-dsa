class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        candidate = nums[0]
        count = 0 

        for i in range(len(nums)):

            if nums[i] == candidate :
                count+=1
            elif nums[i]!= candidate :
                count-=1
            
            if count == 0 :
                candidate =nums[i]
                count+=1
                

                
        
        return candidate 
        
        """THIS ALGOI IS CALLED AS MOORE VOTING ALGORITHM THE TIME COMPLEXITY OF THIS ALGORITHM IS O(N) AND SPACE COMPLEXITY IS O(1)"""