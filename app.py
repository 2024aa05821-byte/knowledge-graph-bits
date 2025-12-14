
from flask import Flask, render_template, request, jsonify
import networkx as nx
from pyvis.network import Network
import pandas as pd

app = Flask(__name__)
G = nx.DiGraph()

def visualize_graph():
    net = Network(height="500px", width="100%", directed=True)
    net.from_nx(G)
    net.save_graph("static/graph.html")

@app.route("/")
def home():
    visualize_graph()
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add_relationship():
    data = request.json
    G.add_edge(data["entity1"], data["entity2"], label=data["relation"])
    visualize_graph()
    return jsonify({"message": "Relationship added"})

@app.route("/query", methods=["POST"])
def query_graph():
    entity = request.json["entity"]
    results = []
    for n in G.successors(entity):
        results.append({"entity": n, "relationship": G[entity][n]["label"]})
    return jsonify(results)

@app.route("/upload", methods=["POST"])
def upload_csv():
    df = pd.read_csv(request.files["file"])
    for _, row in df.iterrows():
        G.add_edge(row["Entity1"], row["Entity2"], label=row["Relationship"])
    visualize_graph()
    return jsonify({"message": "CSV uploaded"})

if __name__ == "__main__":
    app.run(debug=True)
