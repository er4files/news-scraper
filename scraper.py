from flask import Flask, request, jsonify, render_template
from scraper_utils import scrape_detik

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/search")
def api_search():
    query = request.args.get("q")
    if not query:
        return jsonify({"error": "Query parameter ?q= is required"}), 400

    data = scrape_detik(query)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
