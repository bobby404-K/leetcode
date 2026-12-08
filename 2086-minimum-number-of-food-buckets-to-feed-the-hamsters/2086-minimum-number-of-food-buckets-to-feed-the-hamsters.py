class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = list(hamsters)
        count = 0

        for i in range(len(buckets)):
            if buckets[i] == 'H':
                if i > 0 and buckets[i - 1] == 'B':
                    continue

                if i + 1 < len(buckets) and buckets[i + 1] == '.':
                    buckets[i + 1] = 'B'
                    count += 1

                elif i > 0 and buckets[i - 1] == '.':
                    buckets[i - 1] = 'B'
                    count += 1

                else:
                    return -1

        return count
