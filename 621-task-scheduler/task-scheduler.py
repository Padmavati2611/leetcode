
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        from collections import Counter

        count = Counter(tasks)

        max_freq = max(count.values())

        max_count = sum(1 for freq in count.values() if freq == max_freq)

        intervals = (max_freq - 1) * (n + 1) + max_count

        return max(len(tasks), intervals)
