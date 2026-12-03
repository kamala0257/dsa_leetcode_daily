
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topoSort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            return result if len(result) == size else []

        item_order = topoSort(item_graph, item_indegree, n)
        group_order = topoSort(group_graph, group_indegree, m)

        if not item_order or not group_order:
            return []

        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result
