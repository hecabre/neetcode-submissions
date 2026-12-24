"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        print([(x.start, x.end) for x in intervals])
        for hour in range(len(intervals) - 1):
            if intervals[hour].end > intervals[hour + 1].start:
                return False
        return True