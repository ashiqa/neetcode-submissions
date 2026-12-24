class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        # starting with smaller array, so valid mid point is assigned to 2nd array
        # for eg. if 2nd array is [], invalid index is accessed as midpt
        if len(nums2) < len(nums1):
            nums1, nums2 = nums2, nums1

        l1 = len(nums1)
        l2 = len(nums2)
        total = l1 + l2

        # median position in merged array
        half = total // 2

        l, r = 0, l1 - 1
        
        while True:
            # binary search on midpoint of first array 
            mid1 = (l + r) // 2

            # midpoint of 2nd array when first is fixed
            mid2 = half - mid1 - 2
            
            # xxxA|Byyy
            # the left (A) and right (B) evaluates the before and after element of midpoints for both arrays 
            left1 =  nums1[mid1] if mid1 >=0 else -float('inf')
            right1 = nums1[mid1 + 1]  if mid1 + 1 < l1 else float('inf')
            # print("mids", mid1, mid2)
            left2 =  nums2[mid2] if mid2 >=0 else -float('inf')
            right2 = nums2[mid2 + 1] if mid2 + 1 < l2 else float('inf')
            # print("nums1", left1, right1)
            # print("nums2", left2, right2)

            # if the ascending order is maintained cross array we have found the right midpoint at each array which when combined simulates the midpoint in the merged array
            if left1 <= right2 and left2 <= right1:
                if total % 2 == 1:
                    return min(right1, right2)
                else:
                    return (max(left1, left2) + min(right1, right2)) / 2
            else:
                if left1 > right2:
                    r = mid1 - 1 
                elif left2 > right1:
                    l = mid1 + 1
        return 0
