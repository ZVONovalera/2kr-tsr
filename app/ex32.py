
from http.client import HTTPException

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
sample_product_1 = {
 "product_id": 123,
 "name": "Smartphone",
 "category": "Electronics",
 "price": 599.99
}
sample_product_2 = {
 "product_id": 456,
 "name": "Phone Case",
 "category": "Accessories",
 "price": 19.99
}
sample_product_3 = {
 "product_id": 789,
 "name": "Iphone",
 "category": "Electronics",
 "price": 1299.99
}
sample_product_4 = {
 "product_id": 101,
 "name": "Headphones",
 "category": "Accessories",
 "price": 99.99
}
sample_product_5 = {
 "product_id": 202,
 "name": "Smartwatch",
 "category": "Electronics",
 "price": 299.99
}
sample_products = [sample_product_1, sample_product_2, sample_product_3,
sample_product_4, sample_product_5]

class productModel(BaseModel):
    product_id : int
    name : str
    category : str
    price : float = Field(ge = 0, default = 10)



@app.get("/product/search", response_model = list[productModel])
async def returnsomeone(
        category : str | None = None,
        keyword : str | None = None,
        limit : int = 10):
    if keyword:
        result = []
        for product in sample_products:

            if keyword.lower() in product["name"].lower() and (category == product["category"] or category == None):
                result.append(product)
            else:
                continue
        return result[:limit]
    if category:
        result = []
        for product in sample_products:

            if category == product["category"]:
                result.append(product)
        return result[:limit]
    raise HTTPException(404)

@app.get("/product/{product_id}",response_model = productModel)
async def returnproduct( product_id : int ):
    for product in sample_products:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(404)















