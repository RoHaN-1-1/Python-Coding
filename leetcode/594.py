# Longest Harmonious Subsequence
class Solution:
    def findLHS(self, nums: list[int]) -> int:
        count = {}
        ans = 0

        for num in nums:
            count[num] = count.get(num,0)+1

        for num in count:
            if num +1 in count:
                ans = max(ans,count[num]+count[num+1])
        return ans