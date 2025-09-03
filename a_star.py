import heapq

WEATHER_PENALTY = {
    'clear': 0,
    'rain': 5,
    'snow': 10,
    'stormy': 15,
}

def heuristic(node, goal):
    # Simple heuristic: absolute difference between first characters (customize as needed)
    return abs(ord(node[0]) - ord(goal[0]))

def a_star(graph, start, goal):
    open_list = []
    heapq.heappush(open_list, (0 + heuristic(start, goal), 0, 0, 0, start, []))
    closed_set = set()

    while open_list:
        f, dist_so_far, time_so_far, cost_so_far, current, path = heapq.heappop(open_list)

        if current == goal:
            return {
                "path": path + [current],
                "total_distance": dist_so_far,
                "total_time": time_so_far,
                "total_cost": cost_so_far
            }

        if current in closed_set:
            continue
        closed_set.add(current)

        for edge in graph.get(current, []):
            neighbor = edge['node']
            if edge['occupied']:
                continue  # Skip occupied edges
            
            weather_penalty = WEATHER_PENALTY.get(edge['weather'], 0)
            new_dist = dist_so_far + edge['distance']
            new_time = time_so_far + edge['time'] + weather_penalty
            new_cost = cost_so_far + edge['cost']
            f_score = new_dist + heuristic(neighbor, goal)
            
            if neighbor not in closed_set:
                heapq.heappush(open_list, (f_score, new_dist, new_time, new_cost, neighbor, path + [current]))

    return None  # No path found
