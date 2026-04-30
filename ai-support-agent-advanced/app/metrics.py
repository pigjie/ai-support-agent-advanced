class Metrics:
    def __init__(self):
        self.total = 0
        self.ai = 0
        self.routes = {"faq": 0, "order": 0, "human": 0}

    def log(self, source):
        self.total += 1
        if source != "human":
            self.ai += 1
        self.routes[source] += 1

    def report(self):
        return {
            "total_requests": self.total,
            "ai_resolution_rate": round(self.ai / self.total, 2) if self.total else 0,
            "route_distribution": self.routes
        }

metrics = Metrics()