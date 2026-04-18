import heapq


def dijkstra(graph, start, end):
    queue = [(0, start, [])]
    visited = set()
    while queue:
        (cost, u, path) = heapq.heappop(queue)
        if u in visited: continue

        path = path + [u]
        visited.add(u)

        if u == end: return cost, path

        for v, c in graph[u].items():
            if v not in visited:
                heapq.heappush(queue, (cost + c, v, path))
    return float("inf"), []


flights = {
    'Москва': {'Париж': 15000, 'Лондон': 20000},
    'Париж': {'Лондон': 5000, 'Рим': 7000},
    'Лондон': {'Рим': 10000},
    'Рим': {}
}


if __name__ == '__main__':
    print(dijkstra(flights, 'Москва', 'Рим'))
