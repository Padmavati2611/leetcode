
class Solution:
    def checkRecord(self, s: str) -> bool:

        # Check whether the student was absent 2 or more times
        if s.count('A') >= 2:
            return False

        # Check whether the student was late for 3 consecutive days
        if 'LLL' in s:
            return False

        return True
