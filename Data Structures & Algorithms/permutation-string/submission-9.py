class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        res = [0] * 26
        window = [0] * 26
        left = 0

        for letter in s1:
            res[ord(letter) - ord('a')] += 1
        
        for right in range(len(s2)):
            curr = right - left + 1
            window[ord(s2[right]) - ord('a')] += 1
            if curr > len(s1):
                window[ord(s2[left]) - ord('a')] -= 1
                left += 1
            if window == res:
                return True

        return False