
class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)

        graph = [[] for _ in range(n)]

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = [False] * n
        result = list(s)

        for i in range(n):

            if visited[i]:
                continue

            stack = [i]
            visited[i] = True
            indices = []

            while stack:
                node = stack.pop()
                indices.append(node)

                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)

            chars = [s[j] for j in indices]

            indices.sort()
            chars.sort()

            for j in range(len(indices)):
                result[indices[j]] = chars[j]

        return "".join(result)
