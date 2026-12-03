class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        nonOverlap = []

        for i in intervals:
            # After i iterations , nonOverlap array contains all non-overlapping intervals up to i-th element of original interval array
            if nonOverlap:
                prevInterval = nonOverlap[-1]
                if i[0] > prevInterval[1]: # completely nonOverlapping
                    nonOverlap.append(i)
                elif i[1] > prevInterval[1]: # merged interval
                    nonOverlap[-1] = [prevInterval[0], i[1]]
                # last case is for when the interval is completely absorbed
            else:
                nonOverlap.append(i)
        return nonOverlap



        