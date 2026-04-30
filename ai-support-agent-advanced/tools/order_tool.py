class OrderTool:
    def run(self, query):
        if "订单" in query:
            return "订单状态：已发货，预计明天送达"
        return None