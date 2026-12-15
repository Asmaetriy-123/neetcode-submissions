class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        i=count=0
        ans=[]
        while i<len(nums) and count<2:
            if i==len(nums)-1:
                ans.append(nums[i])
                i=0
                count+=1
            else:    
                ans.append(nums[i])
                i+=1 
            
            
        return ans    
        