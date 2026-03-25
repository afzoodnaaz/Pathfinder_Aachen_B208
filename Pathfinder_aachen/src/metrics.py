import pandas as pd


class Metrics:
    def __init__(self, router, cases):
        self.router = router
        self.cases = cases

    def evaluate_all_cases(self):
        results = []

        for _, row in self.cases.iterrows():
            start_node = row["start_location"]
            case_id = row["case_id"]

            nearest_hospital, _, _ = self.router.find_nearest_hospital(start_node)

            dijkstra_path, dijkstra_distance = self.router.dijkstra(start_node, nearest_hospital)
            astar_path, astar_distance = self.router.a_star(start_node, nearest_hospital)

            results.append({
                "case_id": case_id,
                "start_location": start_node,
                "nearest_hospital": nearest_hospital,
                "dijkstra_path": " -> ".join(dijkstra_path),
                "astar_path": " -> ".join(astar_path),
                "dijkstra_distance_km": round(dijkstra_distance, 2),
                "astar_distance_km": round(astar_distance, 2),
                "match": dijkstra_distance == astar_distance
            })

        return pd.DataFrame(results)

    def save_results(self, results_df, filename="output/evaluation_results.csv"):
        results_df.to_csv(filename, index=False)