class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        # given an array of integers cost where cost[i] is the cost of taking a step from the ith
        # floor of a staircase. After paying the cost, you can step to either the
        # (i+1)th floor or the (i+2)th floor.
        # you may choose to start at the index `0` or the index `1` floor.
        # return the minimum cost to reach the top of the staircase, i.e. just past the last index in cost.

        point1, point2 = cost[0], cost[1]

        for i in range (2, len(cost)):
            point1, point2 = point2, min(point1, point2) + cost[i]
        
        return min(point1,point2)