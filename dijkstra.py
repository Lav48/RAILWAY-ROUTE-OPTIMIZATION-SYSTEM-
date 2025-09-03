import heapq

WEATHER_PENALTY = {
    'clear': 0,
    'rain': 5,
    'snow': 10,
    'stormy': 15,
}

def dijkstra(graph, start, goal):
    heap = [(0, 0, 0, start, [])]  # (distance, time, cost, node, path)
    visited = set()

    while heap:
        dist_so_far, time_so_far, cost_so_far, current, path = heapq.heappop(heap)
        
        if current == goal:
            return {
                "path": path + [current],
                "total_distance": dist_so_far,
                "total_time": time_so_far,
                "total_cost": cost_so_far
            }

        if current in visited:
            continue
        visited.add(current)

        for edge in graph.get(current, []):
            if edge['occupied']:
                continue

            neighbor = edge['node']
            weather_penalty = WEATHER_PENALTY.get(edge['weather'], 0)
            new_dist = dist_so_far + edge['distance']
            new_time = time_so_far + edge['time'] + weather_penalty
            new_cost = cost_so_far + edge['cost']

            if neighbor not in visited:
                heapq.heappush(heap, (new_dist, new_time, new_cost, neighbor, path + [current]))

    return None
