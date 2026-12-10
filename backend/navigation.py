import heapq

# Temporary sample graph
graph = {
    "Main Gate": {"Library": 100, "Canteen": 150},
    "Library": {"Main Gate": 100, "Main Block": 80},
    "Canteen": {"Main Gate": 150, "Main Block": 120},
    "Main Block": {"Library": 80, "Canteen": 120}
}

# Temporary coordinates (replace with surveyed campus coordinates)
coordinates = {
    "Main Gate": [13.0100, 76.1000],
    "Library": [13.0105, 76.1005],
    "Canteen": [13.0110, 76.1010],
    "Main Block": [13.0115, 76.1015]
}

WALKING_SPEED = 80  # metres per minute


def shortest_path(start, end):

    if start not in graph:
        raise ValueError(f"Unknown starting point: {start}")

    if end not in graph:
        raise ValueError(f"Unknown destination: {end}")

    distances = {place: float("inf") for place in graph}
    distances[start] = 0

    previous = {}
    queue = [(0, start)]

    while queue:
        distance, current = heapq.heappop(queue)

        if distance > distances[current]:
            continue

        if current == end:
            break

        for neighbour, weight in graph[current].items():
            new_distance = distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current
                heapq.heappush(queue, (new_distance, neighbour))

    if distances[end] == float("inf"):
        return None

    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    route_coordinates = [
        coordinates[place] for place in path
    ]

    distance = distances[end]
    walking_time = round(distance / WALKING_SPEED, 1)

    directions = [
        f"Proceed from {path[i]} to {path[i + 1]}"
        for i in range(len(path) - 1)
    ]

    return {
        "start": start,
        "destination": end,
        "distance": distance,
        "estimated_walking_time_minutes": walking_time,
        "route_coordinates": route_coordinates,
        "directions": directions
    }