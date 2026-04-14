import requests as R
from datetime import datetime

url = "https://dummyjson.com/products"

limit = 20
offset = 0
page = 1

data = []

while True:
    try:
        params = {
            'limit' : limit,
            'skip' : offset
        }

        result= R.get(url, params=params).json()
        products = result['products']
        data.append({
            'page':page,
            'data':products,
            'date':datetime.now()
        })

        if len(products) < limit:
            print(f'all data extracted total page {page}')
            break

        offset += limit
        page +=1
    except Exception as e:
        print(f'error in page {page}')
        print(e)

