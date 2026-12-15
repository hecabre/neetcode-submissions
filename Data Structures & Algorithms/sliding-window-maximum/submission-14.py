from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left = 0
        stack = deque()
        for right in range(len(nums)):
            while stack and nums[stack[-1]] < nums[right]:
                stack.pop()
            stack.append(right)

            if (right - left + 1) >= k:
                res.append(nums[stack[0]])

                if stack[0] == left:
                    stack.popleft()
                left += 1
        return res