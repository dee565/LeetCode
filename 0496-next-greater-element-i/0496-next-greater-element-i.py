class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st = []
        mp = {}

        for i in range(len(nums2) - 1, -1, -1):
            while st and st[-1] <= nums2[i]:
                st.pop()

            if not st:
                mp[nums2[i]] = -1
            else:
                mp[nums2[i]] = st[-1]

            st.append(nums2[i])

        ans = []

        for num in nums1:
            ans.append(mp[num])

        return ans