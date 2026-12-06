class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        # given an array of integers cost where cost[i] is the cost of taking a step from the ith
        # floor of a staircase. After paying the cost, you can step to either the
        # (i+1)th floor or the (i+2)th floor.
        # you may choose to start at the index `0` or the index `1` floor.
        # return the minimum cost to reach the top of the staircase, i.e. just past the last index in cost.

        mins = {} # step : opt(step)
        mins[0] = cost[0]
        mins[1] = cost[1]
        # opt (i) = min (opt (i-2), opt(i-1)) + cost[i]

        def recurse (ind) -> int:

            if ind in mins:
                return mins[ind]
            
            mins[ind] = min(recurse(ind-1), recurse(ind-2)) + cost[ind]
            return mins[ind]
        
        recurse(len(cost) - 1)
        
        print(mins)

        return min (mins[len(cost) - 1], mins[len(cost) - 2])