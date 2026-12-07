class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        longest = 0
        chars = {}
        for right in range(len(s)):
            if s[right] in chars:
                chars[s[right]] += 1
            else:
                chars[s[right]] = 1
            max_val = max(chars.values()) + k
            current_window = right - left + 1
            while current_window > max_val:
                chars[s[left]] -= 1
                left += 1
                current_window = right - left + 1
            longest = max(current_window, longest)

        return longest