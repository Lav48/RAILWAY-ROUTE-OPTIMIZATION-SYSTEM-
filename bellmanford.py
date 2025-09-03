def bellman_ford(graph, vertices, start, goal):
    """
    graph: dict where keys are nodes and values are lists of edges.
    vertices: list of node names
    start: starting node
    goal: destination node
    """
    # Initialize distance, time, cost and previous node dictionaries
    dist = {v: float('inf') for v in vertices}
    time_taken = {v: float('inf') for v in vertices}
    cost_taken = {v: float('inf') for v in vertices}
    prev = {v: None for v in vertices}

    dist[start] = 0
    time_taken[start] = 0
    cost_taken[start] = 0

    WEATHER_PENALTY = {
        'clear': 0,
        'rain': 5,
        'snow': 10,
        'stormy': 15,
    }

    # Relax edges repeatedly
    for _ in range(len(vertices) - 1):
        for u in graph:
            for edge in graph[u]:
                if edge['occupied']:
                    continue
                v = edge['node']
                w = edge['distance']
                weather_penalty = WEATHER_PENALTY.get(edge['weather'], 0)
                time_edge = edge['time'] + weather_penalty
                cost_edge = edge['cost']

                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    time_taken[v] = time_taken[u] + time_edge
                    cost_taken[v] = cost_taken[u] + cost_edge
                    prev[v] = u

    # Check for negative weight cycles (unlikely in this scenario)
    for u in graph:
        for edge in graph[u]:
            if edge['occupied']:
                continue
            v = edge['node']
            w = edge['distance']
            if dist[u] + w < dist[v]:
                return None  # Negative cycle detected, no valid path

    # If goal is unreachable
    if dist[goal] == float('inf'):
        return None

    # Reconstruct the path from start to goal
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()

    return {
        "path": path,
        "total_distance": dist[goal],
        "total_time": time_taken[goal],
        "total_cost": cost_taken[goal]
    }
