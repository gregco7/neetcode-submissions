class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # given a non-empty array of integers `nums`
        # every integer appears twice except for one
        # return the integer that appears only once.

        # needs: o(n) time and o(1) space
        # in other words: no set.

        # hint: XOR bitwise operation: a ^ b -> sets bits to 1 only if bits are different.

        res = nums[0]
        for i in range (1, len(nums)):
            res = res ^ nums[i]
        return res
        