from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

products = []
product_id_counter = 1

class ProductList(Resource):
    def get(self):
        return products

    def post(self):
        global product_id_counter
        data = request.get_json()
        if not isinstance(data["price"], (int, float)) or data["price"] <= 0:
            return {"error": "Invalid price"}, 400
        product = {"id": product_id_counter, "name": data["name"], "price": data["price"], "in_stock": data["in_stock"]}
        products.append(product)
        product_id_counter += 1
        return product, 201

class Product(Resource):
    def put(self, id):
        data = request.get_json()
        for product in products:
            if product["id"] == id:
                if "price" in data and (not isinstance(data["price"], (int, float)) or data["price"] <= 0):
                    return {"error": "Invalid price"}, 400
                product.update(data)
                return product
        return {"error": "Product not found"}, 404

    def delete(self, id):
        global products
        products = [p for p in products if p["id"] != id]
        return {"message": "Product deleted"}

api.add_resource(ProductList, "/products")
api.add_resource(Product, "/products/<int:id>")

if __name__ == "__main__":
    app.run()