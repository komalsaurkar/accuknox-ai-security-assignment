
from flask import Flask, jsonify

app = Flask(__name__)

# Sample student test scores
students = [
    {"id": 1, "name": "John", "score": 85},
    {"id": 2, "name": "Emma", "score": 90},
    {"id": 3, "name": "David", "score": 75},
    {"id": 4, "name": "Sophia", "score": 95},
    {"id": 5, "name": "Michael", "score": 80}
]
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
