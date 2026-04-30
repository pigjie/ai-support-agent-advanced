from app.router import RouterAgent
from tools.faq_tool import FAQTool
from tools.order_tool import OrderTool

class SupportAgent:
    def __init__(self):
        self.router = RouterAgent()
        self.faq = FAQTool()
        self.order = OrderTool()

    def run(self, query: str):
        route = self.router.route(query)

        if route == "faq":
            result = self.faq.run(query)
            if result:
                return result, "faq"

        if route == "order":
            result = self.order.run(query)
            if result:
                return result, "order"

        return "问题较复杂，已转人工客服", "human"

agent = SupportAgent()