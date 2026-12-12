class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        # given an array of nums of unique integers, return all possible subsets of nums.
        # the solution set must not contain duplicate sets, you may return the solution in any order.

        res = [[]]

        def backtrack(i, lst, curr):
            if i > len(nums) - 1:
                return

            # don't add
            backtrack(i+1, lst, curr.copy())

            # add
            curr.append(nums[i])
            lst.append(curr)
            backtrack(i+1,lst,curr.copy())

        backtrack(0,res, [])

        return res
        