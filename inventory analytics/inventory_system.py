import time
class InventorySystem:

    def __init__(self):
        # Java: List<Map<String, Object>>
        self.products = [
            {"name": "Laptop", "price": 1200, "cat": "Electronics"},
            {"name": "Mouse", "price": 25, "cat": "Electronics"},
            {"name": "Desk Chair", "price": 200, "cat": "Furniture"},
            {"name": "Monitor", "price": 300, "cat": "Electronics"},
            {"name": "Lamp", "price": 45, "cat": "Furniture"}
        ]

    def calculate_analytics(func):
        def wrap(self,*arg,**kwargs):
            print(f"function execution started")
            start = time.time()
            result=func(self,*arg,**kwargs)
            end = time.time()
            print(f"function execution started")
            print(f"time required to evaluate : {end - start}")
            return result
        return wrap

            
    @calculate_analytics
    def get_low_cost_report(self,threshold):
       return [
           {"name": product["name"] , "price": product["price"]}
           for product in self.products
           if product["price"] < threshold
       ]

    @calculate_analytics
    def get_category_map(self):
        return {
            p["name"] : p["price"] 
            for p in self.products
        }

    
        


  
        