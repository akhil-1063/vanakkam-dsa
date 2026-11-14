"""
MY APPROACH --BRUTE FORCE 

class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_element=prices[0]
        min_index=0
        for i in range(1,len(prices)) :

            if prices[i] < min_element :
                min_element = prices[i]
                min_index = i 
        
        if min_index == len(prices)-1 :
            return 0 
        
        else :
            max=prices[min_index]
        

            for j in range (min_index,len(prices)) :

                if prices[j] > max :
                    max=prices[j]
            
            if max==min_element :
                return 0
            else :
                return max - min_element 


THIS APPROCAH WONT WORK FOR TEST CASES IF THERE IS ANOTHER MINIMUM ELEMENT AFTER THE FIRST MINIMUM ELEMENT. SO WE HAVE TO USE ANOTHER APPROACH

SECOND APPROACH WHIH ALSO DIDN'T WORK :

class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        min_sofar = prices[0]
        max_sofar=0
        temp =0 
        profit=0
        temp_profit=0

        if len(prices) ==2 and prices[0] < prices[1] :
            return prices[1] - prices[0]

        for i in range(0,len(prices)):

            if prices[i] < min_sofar :
                temp = prices[i]
                max_sofar = max(prices[i:len(prices)])
                temp_profit = max_sofar - temp

                if temp_profit > profit :
                    min_sofar = prices[i]
                    profit = temp_profit
            
        if min_sofar == prices[0] :
            max_sofar = max(prices[])
            return max_sofar - min_sofar
        
        return profit

X
"""
