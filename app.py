from flask import Flask, request, jsonify
from flask_cors import CORS
import traceback

# import local moviebox_api (make sure folder exists)
import moviebox_api

app = Flask(__name__)
CORS(app)

client = moviebox_api.Client()

@app.route("/")
def home():
    return jsonify({"status": "Moviebox API running"})

@app.route("/search")
def search():
    try:
        query = request.args.get("q")
        if not query:
            return jsonify({"error": "Missing query"}), 400

        results = client.search(query)
        output = []

        for item in results:
            output.append({
                "id": item.id,
                "title": item.title,
                "poster": item.poster,
                "type": getattr(item, "type", "movie")
            })

        return jsonify(output)

    except Exception as e:
        return jsonify({
            "error": str(e),
            "trace": traceback.format_exc()
        })

@app.route("/stream")
def stream():
    try:
        movie_id = request.args.get("id")
        if not movie_id:
            return jsonify({"error": "Missing id"}), 400

        movie = client.get(movie_id)
        streams = getattr(movie, "streams", [])

        if not streams:
            return jsonify({"stream": None, "error": "No streams found"})

        return jsonify({"stream": streams[0].url})

    except Exception as e:
        return jsonify({
            "error": str(e),
            "trace": traceback.format_exc()
        })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
