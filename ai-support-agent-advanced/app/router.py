class RouterAgent:
    def route(self, query: str):
        if "退款" in query or "密码" in query:
            return "faq"

        if "订单" in query or "物流" in query:
            return "order"

        return "fallback"