import os
from http.client import responses

from playwright.sync_api import Playwright

ordersPayload = {
    "orders": [
        {
            "country": "India",
            "productOrderedId": "6960ea76c941646b7a8b3dd5"
        }
    ]
}

class APIUtils:

    def getToken(self, playwright: Playwright, user_credentials):
        userEmail = user_credentials["userEmail"]
        userPassword = user_credentials["userPassword"]
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login",
                                 data={"userEmail": userEmail, "userPassword": userPassword}
                                )
        assert response.ok
        print(response.json())
        responseBody = response.json()
        return responseBody["token"]

    def createOrder(self, playwright: Playwright, user_credentials):
        token = self.getToken(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com") # request is api request
        response = api_request_context.post("/api/ecom/order/create-order",
                                            data=ordersPayload,
                                            headers={"Authorization": token,
                                                    "content-type": "application/json"
                                            })
        print(response.json())
        responseBody = response.json()
        orderId = responseBody["orders"][0]
        return orderId