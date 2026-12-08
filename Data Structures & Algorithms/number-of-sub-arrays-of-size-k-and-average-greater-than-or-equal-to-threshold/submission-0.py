class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        counter = 0
        left = 0
        current_sum = 0
        for right in range(len(arr)):
            current_sum += arr[right]
            if right - left + 1 == k and (current_sum / k) >= threshold:
                counter += 1
            if right - left + 1 == k:
                current_sum -= arr[left]
                left += 1
           
            
        return counter