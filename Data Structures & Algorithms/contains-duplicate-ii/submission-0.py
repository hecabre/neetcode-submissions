class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left = 0
        duplicate = set()
        for right in range(len(nums)):
            window = right - left + 1
            if (right - left) > k:
                duplicate.discard(nums[left])
                left += 1
            if nums[right] not in duplicate:
                duplicate.add(nums[right])
            else:
                    return True
        return False