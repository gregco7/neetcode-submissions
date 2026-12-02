class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        # given an array of integers temperatures
        # where temperatures[i] represent the daily temperatures on the ith day

        # return an array `result` where `result[i]` is the number of days
        # after the ith day before a warmper temperature appears on a feature day.

        # if there is no day in the future where a warmer temperature will appear for the ith day
        # set `result[i]` to `0` instead.

        # example 1. temperatures = [30,38,30,36,35,40,28] - > [1,4,1,2,1,0,0]
        # example 2. temperatures = [22,21,20] -> [0,0,0]

        # ideal: o(n) time, o(n) space

        # methodology, a stack of tuples
        # (temperature, index)
        # on each iteration,
        # you will set the index of the iteration to zero. while holding the original temp
        # then, you will compare the original temp to the top of the stack
        # if its greater, set that value to the difference between both indices. Go until stack is empty
        # or conditional not fulfilled
        # then append to the stack (temperature, index)

        stack = []

        for i in range(len(temperatures)):
            temp = temperatures[i]
            temperatures[i] = 0
            
            while (stack and temp > stack[-1][0]):
                ind = stack.pop()[1]
                temperatures[ind] = i - ind
            
            stack.append((temp,i))
        
        return temperatures


