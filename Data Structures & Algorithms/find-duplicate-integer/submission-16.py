class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        left = nums[0] # 1
        right = nums[0]  #   
        while True:
            left = nums[left]
            right = nums[nums[right]]
            if left == right:
                break
        left = nums[0]
        if right == left:
            return left
        while True:
            left = nums[left]
            right = nums[right]
            if left == right:
                return left