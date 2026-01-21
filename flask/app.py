from flask import Flask, jsonify
import redis
import os

app = Flask(__name__)

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.route("/")
def index():
    try:
        r.incr("hits")
        hits = r.get("hits")
        return jsonify(
            service="flask",
            redis_host=REDIS_HOST,
            hits=hits
        )
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)




# #Import Flask to create web app
# from flask import Flask
# #Import Redis to connect to redis server
# import redis
# #Import os to access env vars
# import os

# #Create Flask app instance
# app = Flask(__name__)

# #   Create Redis client instance
# redis_client = redis.Redis(
#     host="172.17.0.1",
#     port=6379,
#     decode_responses=True
# )

# #Define route for home page
# @app.route("/")
# #Define function to handle requests to home page
# def home():
#     #Increment visit count in Redis and get the new count
#     count = redis_client.incr("visit_count")
#     #Return response with visit count
#     return f"Hello! This page was visited {count} times.\n"

# #Run the app if this file is executed directly
# if __name__ == "__main__":
#     #Start Flask app on all interfaces at port 5000
#     app.run(host="0.0.0.0", port=5000)
