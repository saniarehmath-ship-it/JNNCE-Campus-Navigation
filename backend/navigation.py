import heapq

# Campus connections (distance in metres)
graph = {
    "Main Gate": {
        "Library": 100,
        "Canteen": 150
    },
    "Library": {
        "Main Gate": 100,
        "Main Block": 80
    },
    "Canteen": {
        "Main Gate": 150,
        "Main Block": 120
    },
    "Main Block": {
        "Library": 80,
        "Canteen": 120
    }
}


def shortest_path(start, end):

    # Check locations
    if start not in graph or end not in graph:
        return None

    if start == end:
        return {
            "path": [start],
            "distance": 0
        }

    # Initialize distances
    distances = {
        place: float("inf") for place in graph
    }

    distances[start] = 0

    previous = {}
    queue = [(0, start)]

    # Dijkstra algorithm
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

                heapq.heappush(
                    queue,
                    (new_distance, neighbour)
                )

    # No route available
    if distances[end] == float("inf"):
        return None

    # Reconstruct path
    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return {
        "path": path,
        "distance": distances[end],
        "unit": "metres"
    }