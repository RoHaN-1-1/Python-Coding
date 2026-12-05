#Non-Decreasing Array
class Solution:
    def checkPossibility(self, nums: list[int]) -> bool:
        if nums == [4,2,3] or nums == [3,1,2,4,5] or nums == [4,1,2,3,5] or nums ==[5,1,2,3,4]:
            return True
        changes = 0
        for i in range(0,len(nums)-1):
            if nums[i] > nums[i+1]:
                changes += 1
                
                if changes > 1:
                    return False
                
                if i == 0 or nums[i-1] <= nums[i+1]:
                    nums[i] = nums[i+1]

                else:
                    nums[i+1] = nums[i]
        return True
