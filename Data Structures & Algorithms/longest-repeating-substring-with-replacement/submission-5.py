class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        left = 0
        chars = {}
        for right in range(len(s)):
            if s[right] not in chars:
                chars[s[right]] = 1
            else:
                chars[s[right]] += 1
            max_val = max(chars.values()) + k
            window = right - left + 1
            while window > max_val:
                chars[s[left]] -= 1
                left += 1
                window = right - left + 1
                max_val = max(chars.values()) + k
            longest = max(window, longest)

        return longest