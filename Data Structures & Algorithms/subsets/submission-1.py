class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # more optimal sol, with popping and only one copy
        res = []
        subset = []

        def backtrack(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # add
            subset.append(nums[i])
            backtrack(i + 1)

            # pop -> don't add
            subset.pop()
            backtrack(i + 1)
        
        backtrack(0)
        return res