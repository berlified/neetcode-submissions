class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()

        output = [intervals[0]]

        for curr in intervals[1 :]:

            prev = output[-1]

            if curr[0] <= prev[1]:
                prev[1] = max(curr[1], prev[1])

            else:
                output.append(curr)

        return output