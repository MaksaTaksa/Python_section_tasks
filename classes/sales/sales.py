from typing import List, Dict
from pydantic import BaseModel
import json
from collections import defaultdict

# Модели Pydantic
class Product(BaseModel):
    id: int
    name: str
    price: float

class Customer(BaseModel):
    id: int
    name: str

class Order(BaseModel):
    id: int
    customer_id: int
    product_ids: List[int]

class SalesAnalyzer:
    def __init__(self, products: List[Product], customers: List[Customer], orders: List[Order]):
        self.products = products 
        self.customer = customers
        self.orders = orders
    def analyze(self) -> Dict:
        max_value_idx = 1
        if self.orders != []:
            counter = dict.fromkeys(range(1,len(self.products)+1), 0)
            for order in self.orders:
                for prod_id in order.product_ids:
                        counter[prod_id] += 1
                        max_value_idx = prod_id if counter[prod_id] > counter[max_value_idx] else max_value_idx
            name = self.products[max_value_idx-1].name

            check_list = []
            for order in self.orders:
                check = 0
                for id in order.product_ids:
                    check += self.products[id-1].price
                check_list.append(check)
        else:
            name = None
            counter = {1:0}
            check_list = [0]

        if check_list != []:
            average_check = sum(check_list)/len(check_list)
        else:
            average_check = 0
        return {"popular_product": {"name": name, "sales_count": counter[max_value_idx]},
         "average_check": average_check,
         "total_revenue": sum(check_list)}
        
def load_data(products_path: str, customers_path: str, orders_path: str) -> SalesAnalyzer:
    with open (products_path, "r") as js_products:
        products = [Product(**dictation) for dictation in json.load(js_products)]
    with open (customers_path, "r") as js_customers:
        customers = [Customer(**dictation) for dictation in json.load(js_customers)]
    with open (orders_path, "r") as js_orders:
        orders = [Order(**dictation) for dictation in json.load(js_orders)]
    return SalesAnalyzer(products, customers, orders)

def print_results(analysis: Dict):
    print(f"Самый популярный товар: {analysis['popular_product']['name']} ({analysis['popular_product']['sales_count']} продажи)")
    print(f"Средний чек покупателя: {analysis['average_check']}")
    print(f"Общая выручка: {analysis['total_revenue']}")

if __name__ == "__main__":
    analyzer = load_data("products.json", "customers.json", "orders.json")
    analysis = analyzer.analyze()
    print_results(analysis)