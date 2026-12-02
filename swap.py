
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        result = list(s)

        for indices in groups.values():
            indices.sort()

        chars = {}

        for i in range(n):
            root = find(i)
            if root not in chars:
                chars[root] = []
            chars[root].append(i)

        for root in chars:
            indices = chars[root]
            letters = sorted(s[i] for i in indices)

            for i, ch in zip(indices, letters):
                result[i] = ch

        return ''.join(result)
