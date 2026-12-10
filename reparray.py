
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        mp = {num: i for i, num in enumerate(nums)}

        for a, b in operations:
            i = mp[a]
            nums[i] = b
            del mp[a]
            mp[b] = i

        return nums
