import json

class FAQTool:
    def __init__(self):
        with open("data/faq.json", "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def run(self, query):
        for item in self.data:
            if item["q"] in query:
                return item["a"]
        return None