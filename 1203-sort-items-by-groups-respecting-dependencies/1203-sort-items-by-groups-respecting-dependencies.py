class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree):
            from collections import deque

            queue = deque()

            for i in range(len(indegree)):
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

            return result if len(result) == len(graph) else []

        groupOrder = topoSort(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        itemOrder = topoSort(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        from collections import defaultdict

        groupItems = defaultdict(list)

        for item in itemOrder:
            groupItems[group[item]].append(item)

        result = []

        for g in groupOrder:
            result.extend(groupItems[g])

        return result