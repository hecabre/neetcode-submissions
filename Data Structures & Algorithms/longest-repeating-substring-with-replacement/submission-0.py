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

            max_frec = max(chars.values())

            while (right - left + 1) > max_frec + k:
                chars[s[left]] -= 1
                left += 1

            longest = max((right - left + 1), longest)    

        return longest