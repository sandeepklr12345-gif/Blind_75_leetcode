class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key=lambda x: x[0])

        ans = []
        start_index = 0
        while start_index < len(intervals):
            start = intervals[start_index][0]
            end = intervals[start_index][1]
            next_index = start_index + 1
            while next_index < len(intervals) and end >= intervals[next_index][0]:
                end = max(end, intervals[next_index][1])
                next_index += 1
            ans.append([start, end])
            start_index = next_index
        return ans
