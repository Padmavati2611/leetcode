
class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        minutes = []

        # Convert each time into minutes
        for t in timePoints:
            hours, mins = map(int, t.split(":"))
            total = hours * 60 + mins
            minutes.append(total)

        # Sort the times
        minutes.sort()

        # Find the minimum difference
        min_diff = 1440

        for i in range(1, len(minutes)):
            diff = minutes[i] - minutes[i - 1]
            min_diff = min(min_diff, diff)

        # Check difference across midnight
        circular_diff = 1440 - minutes[-1] + minutes[0]
        min_diff = min(min_diff, circular_diff)

        return min_diff
