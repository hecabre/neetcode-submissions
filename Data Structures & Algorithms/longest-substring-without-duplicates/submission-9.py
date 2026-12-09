class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        current = 0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                current = right - left
                longest = max(current, longest)
                seen.discard(s[left])
                left += 1
            seen.add(s[right])
            current = right - left + 1
            longest = max(current, longest)
        return longest