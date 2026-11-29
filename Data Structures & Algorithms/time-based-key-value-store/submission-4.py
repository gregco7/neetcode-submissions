class TimeMap:

    # Constraints 1 <= key.length, value.length <= 100
    # key and value only include lowercase english letters and digits.
    # all the timestamps of set are strictly increasing.

    # Approach 1, map of key -> array of val tuples.
        # Alice -> [(1, "happy")]
        # Need to find the max number in the tuple list so far thats <= timestamp.

        # Binary Search, [1 3 5 7] | timestamp: 6
        # A while loop iteration that notes the largest seen thats <= timestamp
        # Iteration 1: 3 (jotted down, reduce to [5, 7])
        # Iteration 2: 5 (jotted down, reduce to [7])
        # Nothing jotted down, next loop terminates.

        # Binary Search, [1 3 5 7] | timestamp: 1
        # Iteration 1: 3 (not jotted, reduced to [1])
        # Iteration 2: 1 <= timestamp, jotted down
        # Next loop terminates.

        # Binary Search, [1 3 5 7] | timestamp: 0
        # Iteration 1: 3 (not jotted, reduced to [1])
        # 1 <= timestamp = false, not jotted
        # Next loop terminates

        # Alice -> [(1, "happy"), (3, "happy")]

    def __init__(self):
        # Design a time-based key value data structure that can store multiple values
        # for the same key at different time stamps, and retrieve the key's value at a certain timestmap.
        # Initializes the object of the data structure

        # key : tuples list

        self.timemap = {} 

    def set(self, key: str, value: str, timestamp: int) -> None:
        # stores the key `key` with the value `value` at the given timestamp.
        ourLst = self.timemap.get(key,[])
        ourLst.append((timestamp,value))
        self.timemap[key] = ourLst

    def get(self, key: str, timestamp: int) -> str:
        
        # returns a value such that `set` was called previously
        # with timestamp_prev <= timestamp
        # if there are multiple such values, it returns the value associated with the largest timestamp_prev
        # If there are no values, it returns "".

        ourLst = self.timemap.get(key,[])
        if not ourLst:
            return ""
        
        maxTimeStamp = -1
        l,r = 0, len(ourLst) - 1
        # We are searching for the max time stamp <= timestamp

        while l <= r:
            m = (l + r) // 2
            currTimeStamp = ourLst[m][0]

            if currTimeStamp <= timestamp:
                maxTimeStamp = max(maxTimeStamp,m)

            if (currTimeStamp == timestamp):
                break
            elif currTimeStamp < timestamp:
                l = m + 1
            else:
                r = m - 1

        if maxTimeStamp < 0:
            return ""
        else:
            return ourLst[maxTimeStamp][1] # (timestamp, state) -> state

