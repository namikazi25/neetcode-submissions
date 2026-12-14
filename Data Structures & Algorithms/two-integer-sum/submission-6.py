class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i in range(len(nums)):
            left = target - nums[i]
            if left in dict:
                return [dict[left], i]
            else: 
                dict[nums[i]] = i
            