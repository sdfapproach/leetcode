# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/?envType=daily-question&envId=2026-12-03
# Sort Items by Groups Respecting Dependencies

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_degree = [0] * n
        group_degree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_degree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_degree[group[i]] += 1

        def topological_sort(graph, degree):
            queue = deque(
                i for i in range(len(degree))
                if degree[i] == 0
            )

            order = []

            while queue:
                u = queue.popleft()
                order.append(u)

                for v in graph[u]:
                    degree[v] -= 1

                    if degree[v] == 0:
                        queue.append(v)

            return order

        item_order = topological_sort(
            item_graph, item_degree
        )

        group_order = topological_sort(
            group_graph, group_degree
        )

        if len(item_order) != n or len(group_order) != m:
            return []

        groups = [[] for _ in range(m)]

        for i in item_order:
            groups[group[i]].append(i)

        answer = []

        for g in group_order:
            answer.extend(groups[g])

        return answer