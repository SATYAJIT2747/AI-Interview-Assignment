# Task 2: fetch student scores from an API, compute the average, draw a bar chart.
# I could not find a public "student scores" API, so I start a small local API
# (Python's built-in http.server) that returns the data as JSON. The fetching
# code is the same as it would be for a real API, only the URL changes.
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STUDENTS = [
    {"name": "Aarav", "score": 78}, {"name": "Diya", "score": 92},
    {"name": "Rohan", "score": 65}, {"name": "Sneha", "score": 88},
    {"name": "Kabir", "score": 54}, {"name": "Ananya", "score": 95},
    {"name": "Vikram", "score": 71}, {"name": "Priya", "score": 83},
]


class ScoresAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/scores":
            body = json.dumps({"students": STUDENTS}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):  # keep the console clean
        pass


def start_mock_api():
    # port 0 = let the OS pick any free port
    server = HTTPServer(("127.0.0.1", 0), ScoresAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def fetch_scores(url):
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    # ignore records with a missing / non-numeric score
    return [s for s in resp.json()["students"] if isinstance(s.get("score"), (int, float))]


def main():
    server = start_mock_api()
    port = server.server_address[1]
    students = fetch_scores(f"http://127.0.0.1:{port}/api/scores")
    server.shutdown()

    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]
    avg = sum(scores) / len(scores)

    print("Students fetched:", len(students))
    for s in students:
        print(f"  {s['name']:<8} {s['score']}")
    print(f"Average score: {avg:.2f}")

    # bars above the average in one colour, below in another
    colors = ["#4C72B0" if sc >= avg else "#DD8452" for sc in scores]
    plt.figure(figsize=(8, 4.5))
    bars = plt.bar(names, scores, color=colors)
    plt.axhline(avg, color="black", linestyle="--", linewidth=1, label=f"Average = {avg:.2f}")
    for b, sc in zip(bars, scores):
        plt.text(b.get_x() + b.get_width() / 2, sc + 1, str(sc), ha="center", fontsize=9)
    plt.ylim(0, 105)
    plt.ylabel("Score (out of 100)")
    plt.title("Student Test Scores")
    plt.legend()
    plt.tight_layout()
    plt.savefig("scores_chart.png", dpi=150)
    print("Chart saved to scores_chart.png")


if __name__ == "__main__":
    main()
