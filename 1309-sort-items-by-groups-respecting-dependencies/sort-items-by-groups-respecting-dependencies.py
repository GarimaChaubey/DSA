
from collections import deque, defaultdict

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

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

            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) != len(indegree):
                return []

            return order

        itemOrder = topoSort(itemGraph, itemIndegree)
        groupOrder = topoSort(groupGraph, groupIndegree)

        if not itemOrder or not groupOrder:
            return []

        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        result = []

        for g in groupOrder:
            result.extend(groupedItems[g])

        return result
