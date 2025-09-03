# Graph_Build.py

class Graphbuild:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, distance, time, weather, ticket_cost, occupied):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []

        # Normalize weather
        weather = weather.lower()

        self.graph[u].append({
            "node": v,
            "distance": distance,
            "time": time,
            "weather": weather,
            "cost": ticket_cost,
            "occupied": occupied
        })
        self.graph[v].append({
            "node": u,
            "distance": distance,
            "time": time,
            "weather": weather,
            "cost": ticket_cost,
            "occupied": occupied
        })

    def build_network(self, shift):
        occupied_map = {
            "Morning": {"Track1": True, "Track2": False},
            "Afternoon": {"Track1": False, "Track2": True},
            "Evening": {"Track1": False, "Track2": False}
        }
        track_status = occupied_map.get(shift, {})

        self.add_edge("A", "B", 10, 15, "Clear", 50, track_status.get("Track1", False))
        self.add_edge("B", "C", 8, 10, "Rainy", 40, track_status.get("Track2", False))
        self.add_edge("New Delhi", "Mumbai", 1400, 17, "Good", 50, track_status.get("Track1", False))
        self.add_edge("Mumbai", "Chennai", 1300, 22, "Moderate", 45, track_status.get("Track2", False))
        self.add_edge("Chennai", "Kolkata", 1600, 28, "Good", 55, track_status.get("Track3", False))
        self.add_edge("Kolkata", "Bangalore", 1870, 32, "Bad", 60, track_status.get("Track4", False))
        self.add_edge("Bangalore", "Hyderabad", 570, 9, "Good", 40, track_status.get("Track5", False))
        self.add_edge("Hyderabad", "Pune", 560, 8, "Moderate", 38, track_status.get("Track6", False))
        self.add_edge("Pune", "Lucknow", 1280, 20, "Bad", 52, track_status.get("Track7", False))
        self.add_edge("Lucknow", "Jaipur", 580, 10, "Good", 37, track_status.get("Track8", False))
        self.add_edge("Jaipur", "Ahmedabad", 670, 11, "Good", 35, track_status.get("Track9", False))
        self.add_edge("Ahmedabad", "Surat", 270, 4, "Good", 25, track_status.get("Track10", False))
        self.add_edge("Surat", "Kanpur", 1180, 19, "Moderate", 45, track_status.get("Track11", False))
        self.add_edge("Kanpur", "Indore", 820, 13, "Good", 33, track_status.get("Track12", False))
        self.add_edge("Indore", "Patna", 900, 15, "Good", 34, track_status.get("Track13", False))
        self.add_edge("Patna", "Varanasi", 240, 5, "Good", 20, track_status.get("Track14", False))
        self.add_edge("Varanasi", "Chandigarh", 940, 14, "Moderate", 42, track_status.get("Track15", False))
        self.add_edge("Chandigarh", "New Delhi", 250, 3, "Good", 22, track_status.get("Track16", False))
        self.add_edge("Mumbai", "Jaipur", 1150, 18, "Moderate", 48, track_status.get("Track17", False))
        self.add_edge("Bangalore", "Surat", 1240, 21, "Bad", 50, track_status.get("Track18", False))
        self.add_edge("Dehradun", "New Delhi", 250, 4, "Good", 23, track_status.get("Track19", False))
        self.add_edge("Dehradun", "Chandigarh", 170, 3, "Good", 20, track_status.get("Track20", False))
        self.add_edge("Dehradun", "Lucknow", 500, 7, "Moderate", 30, track_status.get("Track21", False))

