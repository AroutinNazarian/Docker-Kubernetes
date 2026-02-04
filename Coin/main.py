
from flask import Flask
from redis import Redis
import requests
import os



app = Flask(__name__)
redis = Redis(host = 'my-redis', port = 6379)

result = {}

coin_name = os.getenv('coin_name')
expire_time = int(os.environ.get('expire_time'))


@app.route('/' , methods = ['GET'])

def function():
    print(f"expire_time:{expire_time}")
    if(redis.exists(coin_name) == 1):
        result['name'] = coin_name
        result['price'] = redis.get(coin_name)
        return result

    else:
        api_call = requests.get('https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&order=market_cap_desc&per_page=100&page=1&sparkline=false').json()
        result['name'] = api_call[0]['name']
        result['price'] = api_call[0]['current_price']
        redis.set(result['name'],result['price'], expire_time)
        return result

if(__name__ == "__main__"):
    app.run(host = '0.0.0.0', port = os.getenv('port'),debug=True)



