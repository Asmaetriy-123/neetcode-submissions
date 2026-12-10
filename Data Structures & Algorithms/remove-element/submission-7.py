class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0
        left_pointer=0
        right_pointer=len(nums)-1
        #for num in nums:
        while left_pointer<=right_pointer:
            if nums[left_pointer]==val:
                nums[left_pointer]=nums[right_pointer]
                right_pointer-=1   

            else:
                k+=1
                left_pointer+=1
               

        return k          

        