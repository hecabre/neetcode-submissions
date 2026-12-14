class Solution:
    def minWindow(self, s: str, t: str) -> str:
        chars = {}
        left = 0 
        matches = 0
        window = float("inf")
        res = ""
        current = {}
        best_left = 0
        best_right = 0
        for char in t:
            if char in chars:
                chars[char] += 1
            else:
                chars[char] = 1

        for right in range(len(s)):
            if s[right] in current:
                current[s[right]] += 1
            else:
                current[s[right]] = 1
            if s[right] in chars:
                if current[s[right]] == chars[s[right]]:
                    matches += 1
                while matches == len(chars):
                    if window > (right - left + 1):
                        best_left = left
                        best_right = right
                        window = (right - left + 1)
                    if s[left] in current:
                        current[s[left]] -= 1
                        if s[left] in chars and current[s[left]] < chars[s[left]]:
                            matches -= 1
                        left += 1
        for char in range(best_left, best_right + 1):
            res += str(s[char])
        if window == float("inf"):
            return ""
        else:
            return res
