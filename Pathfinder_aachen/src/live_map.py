import folium
import os


class LiveMap:
    def __init__(self, graph):
        self.graph = graph
        self.map = folium.Map(location=[50.7753, 6.0839], zoom_start=13)

    def add_locations(self, locations):
        for i, (_, row) in enumerate(locations.iterrows()):
            label = chr(65 + i)  

            folium.Marker(
                location=[row["latitude"], row["longitude"]],
                popup=f"{label}: {row['name']}",
                icon=folium.DivIcon(html=f"""
                    <div style="
                        font-size: 12px;
                        font-weight: bold;
                        color: white;
                        background-color: black;
                        border-radius: 50%;
                        width: 25px;
                        height: 25px;
                        text-align: center;
                        line-height: 25px;
                    ">{label}</div>
                """)
            ).add_to(self.map)

    def add_hospitals(self, hospitals):
        for i, (_, row) in enumerate(hospitals.iterrows()):
            label = f"H{i+1}"

            folium.Marker(
                location=[row["latitude"], row["longitude"]],
                popup=f"{label}: {row['name']}",
                icon=folium.DivIcon(html=f"""
                    <div style="
                        font-size: 12px;
                        font-weight: bold;
                        color: white;
                        background-color: red;
                        border-radius: 50%;
                        width: 25px;
                        height: 25px;
                        text-align: center;
                        line-height: 25px;
                    ">{label}</div>
                """)
            ).add_to(self.map)

    def add_graph_edges(self):
        for node1, node2, _ in self.graph.edges(data=True):
            lat1 = self.graph.nodes[node1]["latitude"]
            lon1 = self.graph.nodes[node1]["longitude"]
            lat2 = self.graph.nodes[node2]["latitude"]
            lon2 = self.graph.nodes[node2]["longitude"]

            folium.PolyLine(
                locations=[(lat1, lon1), (lat2, lon2)],
                color="purple",
                weight=3,
                opacity=0.8
            ).add_to(self.map)

    def add_route(self, path):
        for i in range(len(path) - 1):
            node1 = path[i]
            node2 = path[i + 1]

            lat1 = self.graph.nodes[node1]["latitude"]
            lon1 = self.graph.nodes[node1]["longitude"]
            lat2 = self.graph.nodes[node2]["latitude"]
            lon2 = self.graph.nodes[node2]["longitude"]

            folium.PolyLine(
                locations=[(lat1, lon1), (lat2, lon2)],
                color="green",
                weight=5,
                opacity=0.9
            ).add_to(self.map)

    def save_map(self, filename="output/aachen_route_map.html"):
        os.makedirs("output", exist_ok=True)
        self.map.save(filename)