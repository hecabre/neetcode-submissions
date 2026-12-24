class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        repeat = set()
        longest = 0
        current = 0
        for right in range(len(s)):
            while s[right] in repeat:
                repeat.discard(s[left])
                left += 1
            repeat.add(s[right])
            current = right - left + 1
            longest = max(current, longest)
        return longest