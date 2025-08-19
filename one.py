class Solution():
    def twosum(self,list1,target):
        dict={}
        for i,num in enumerate(list1):
            counter=target - num
            if counter in dict:
                return[dict[counter],i]
            else:
                dict[num]=i


solution = Solution()
list1=[1,2,3,4,5,6]
target=9
print(solution.twosum(list1,target))