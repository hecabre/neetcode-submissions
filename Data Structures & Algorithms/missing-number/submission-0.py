class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum_nums = (len(nums)*(len(nums) + 1)) // 2
        current_sum = 0
        for num in nums:
            current_sum += num
        return sum_nums - current_sum