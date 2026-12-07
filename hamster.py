
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        count = 0
        buckets = [False] * n

        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and buckets[i - 1]:
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets[i + 1] = True
                    count += 1

                elif i > 0 and hamsters[i - 1] == '.':
                    buckets[i - 1] = True
                    count += 1

                else:
                    return -1

        return count
