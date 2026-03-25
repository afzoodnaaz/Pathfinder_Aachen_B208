import heapq
from math import radians, sin, cos, sqrt, atan2


class RouteEngine:
    def __init__(self, graph):
        self.graph = graph

    def heuristic(self, node1, node2):
        lat1 = self.graph.nodes[node1]["latitude"]
        lon1 = self.graph.nodes[node1]["longitude"]
        lat2 = self.graph.nodes[node2]["latitude"]
        lon2 = self.graph.nodes[node2]["longitude"]

        R = 6371
        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)

        a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        return R * c

    def dijkstra(self, start, goal):
        queue = [(0, start)]
        distances = {node: float("inf") for node in self.graph.nodes}
        previous = {node: None for node in self.graph.nodes}
        distances[start] = 0

        while queue:
            current_distance, current_node = heapq.heappop(queue)

            if current_node == goal:
                break

            for neighbor in self.graph.neighbors(current_node):
                weight = self.graph[current_node][neighbor]["weight"]
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(queue, (distance, neighbor))

        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()

        return path, distances[goal]

    def a_star(self, start, goal):
        queue = [(0, start)]
        g_score = {node: float("inf") for node in self.graph.nodes}
        f_score = {node: float("inf") for node in self.graph.nodes}
        previous = {node: None for node in self.graph.nodes}

        g_score[start] = 0
        f_score[start] = self.heuristic(start, goal)

        while queue:
            _, current_node = heapq.heappop(queue)

            if current_node == goal:
                break

            for neighbor in self.graph.neighbors(current_node):
                weight = self.graph[current_node][neighbor]["weight"]
                tentative_g = g_score[current_node] + weight

                if tentative_g < g_score[neighbor]:
                    previous[neighbor] = current_node
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + self.heuristic(neighbor, goal)
                    heapq.heappush(queue, (f_score[neighbor], neighbor))

        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()

        return path, g_score[goal]

    def find_nearest_hospital(self, start):
        hospitals = [
            node for node, data in self.graph.nodes(data=True)
            if data["type"] == "hospital"
        ]

        best_hospital = None
        best_path = None
        best_distance = float("inf")

        for hospital in hospitals:
            path, distance = self.dijkstra(start, hospital)
            if distance < best_distance:
                best_distance = distance
                best_hospital = hospital
                best_path = path

        return best_hospital, best_path, best_distance