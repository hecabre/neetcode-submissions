class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        first = nums1
        second = nums2
        length = len(nums1) + len(nums2)
        half = length // 2
        
        if len(second) < len(first):
            first, second = second, first

        left = 0
        right = len(first) - 1

        while True:
            mid = (left + right) // 2
            first_ele_second_arr = mid + 1
            remaining = half - first_ele_second_arr
            second_mid = remaining - 1

            first_left = first[mid] if mid >= 0 else float("-infinity")
            first_right = first[mid + 1] if (mid + 1) < len(first) else float("infinity")
            second_left = second[second_mid] if second_mid >= 0 else float("-infinity")
            second_right = second[second_mid + 1] if (second_mid + 1) < len(second) else float("infinity")
            
            if first_left <= second_right and second_left <= first_right:
                if length % 2:
                    return min(first_right, second_right)
                else:
                    return (
                        max(first_left, second_left) + 
                        min(first_right, second_right)
                    ) / 2
            elif first_left > second_right:
                right = mid - 1
            else:
                left = mid + 1

        