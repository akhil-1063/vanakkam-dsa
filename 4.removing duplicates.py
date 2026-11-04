def duplicate(arr) :
            unique =[]

            for i in range (len(arr)) :
                count =0
                for j in range (i):
                    if  arr[i]==arr[j] :
                        count+=1
                
                if count==0 :
                    unique.append(arr[i])
            return unique

""" time complexity of this solution is O(n^2) and the space complexity is O(n) """
