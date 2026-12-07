class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        window = 0 
        left = 0
        for right in range(len(s)):
            current_window = 0
            while s[right] in chars:
                chars.discard(s[left])
                left += 1
            chars.add(s[right])
            current_window = (right - left + 1)
            window = max(current_window, window)

        return window
        
        """
        3 - 0 + 1
        "abcabcbb"
        1 2 3 = 4

        """