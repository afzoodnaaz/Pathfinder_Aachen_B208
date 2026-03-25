from src.dataset_manager import DatasetManager
from src.city_graph import CityGraph
from src.route_engine import RouteEngine
from src.metrics import Metrics
from src.live_map import LiveMap


def main():

    data = DatasetManager()
    data.load_data()

    locations = data.get_locations()
    hospitals = data.get_hospitals()
    cases = data.get_cases()


    graph_builder = CityGraph()
    graph_builder.build_graph(locations, hospitals)
    graph = graph_builder.get_graph()

    print(f"Graph created with {len(graph.nodes)} nodes and {len(graph.edges)} edges")

    
    router = RouteEngine(graph)

    
    start_node = "Aachen Cathedral"
    nearest_hospital, shortest_path, shortest_distance = router.find_nearest_hospital(start_node)

    print(f"\nStart location: {start_node}")
    print(f"Nearest hospital: {nearest_hospital}")
    print(f"Shortest path: {shortest_path}")
    print(f"Distance: {shortest_distance:.2f} km")

    dijkstra_path, dijkstra_distance = router.dijkstra(start_node, nearest_hospital)
    astar_path, astar_distance = router.a_star(start_node, nearest_hospital)

    print("\nDIJKSTRA RESULT")
    print(f"Path: {dijkstra_path}")
    print(f"Distance: {dijkstra_distance:.2f} km")

    print("\nA* RESULT")
    print(f"Path: {astar_path}")
    print(f"Distance: {astar_distance:.2f} km")

    
    tracker = Metrics(router, cases)
    results_df = tracker.evaluate_all_cases()
    tracker.save_results(results_df)

    print("\nALL CASE RESULTS")

    for _, row in results_df.iterrows():
        print(f"\nCase {row['case_id']}")
        print(f"Start Location: {row['start_location']}")
        print(f"Nearest Hospital: {row['nearest_hospital']}")
        print(f"Dijkstra Path: {row['dijkstra_path']}")
        print(f"A* Path: {row['astar_path']}")
        print(f"Dijkstra Distance: {row['dijkstra_distance_km']} km")
        print(f"A* Distance: {row['astar_distance_km']} km")
        print(f"Match: {row['match']}")

    
    map_view = LiveMap(graph)
    map_view.add_locations(locations)
    map_view.add_hospitals(hospitals)
    map_view.add_graph_edges()
    map_view.add_route(dijkstra_path)
    map_view.save_map()

    print("\nMap saved to output/aachen_route_map.html")
    print("Evaluation saved to output/evaluation_results.csv")


if __name__ == "__main__":
    main()