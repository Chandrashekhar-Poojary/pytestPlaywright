from .orderDetails import OrderDetailsPage


class OrdersHistoryPage:

    def __init__(self, page):
        self.page = page

    def selectOrder(self, orderId):
        # Order History page -> order is present - dynamic way
        row = self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button", name="View").click()
        OrderDetailPage = OrderDetailsPage(self.page)
        return OrderDetailPage