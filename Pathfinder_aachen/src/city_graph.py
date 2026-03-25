import networkx as nx
from math import radians, sin, cos, sqrt, atan2


class CityGraph:
    def __init__(self):
        self.graph = nx.Graph()

    def calculate_distance(self, lat1, lon1, lat2, lon2):
        R = 6371  

        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)

        a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        return R * c

    def build_graph(self, locations, hospitals):
        for _, row in locations.iterrows():
            self.graph.add_node(
                row["name"],
                latitude=row["latitude"],
                longitude=row["longitude"],
                type="location"
            )

        for _, row in hospitals.iterrows():
            self.graph.add_node(
                row["name"],
                latitude=row["latitude"],
                longitude=row["longitude"],
                type="hospital"
            )

        nodes = list(self.graph.nodes(data=True))

        for i, (name1, data1) in enumerate(nodes):
            distances = []

            for j, (name2, data2) in enumerate(nodes):
                if i != j:
                    dist = self.calculate_distance(
                        data1["latitude"], data1["longitude"],
                        data2["latitude"], data2["longitude"]
                    )
                    distances.append((name2, dist))

            distances.sort(key=lambda x: x[1])

            for neighbor, dist in distances[:3]:
                self.graph.add_edge(name1, neighbor, weight=dist)

    def get_graph(self):
        return self.graph