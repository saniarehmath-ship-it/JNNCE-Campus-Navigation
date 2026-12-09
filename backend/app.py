from flask import Flask, jsonify, request
from flask_cors import CORS
from navigation import shortest_path
from database import get_all_facilities,get_connection

app = Flask(__name__)
CORS(app)

facilities = [
    {"id": 1, "name": "Main Gate", "category": "Entrance"},
    {"id": 2, "name": "Library", "category": "Academic"},
    {"id": 3, "name": "Canteen", "category": "Food"},
    {"id": 4, "name": "Main Block", "category": "Academic"},
    {"id": 5, "name": "Auditorium", "category": "Events"}
]

VALID_LOCATIONS = [
    "Main Gate", "Library", "Canteen", "Main Block"
]

@app.route("/")
def home():
    return jsonify({
        "message": "JNNCE Campus Navigation API",
        "status": "Running"
    })

@app.route("/api/facilities")
def get_facilities():
    return jsonify(get_all_facilities())
@app.route("/api/search")
def search_facilities():
    query = request.args.get("q", "").strip()

    connection = get_connection()

    results = connection.execute(
        """
        SELECT * FROM facilities
        WHERE name LIKE ? OR category LIKE ?
        """,
        (f"%{query}%", f"%{query}%")
    ).fetchall()

    connection.close()

    results = [dict(facility) for facility in results]

    return jsonify({
        "results": results,
        "count": len(results)
    })


@app.route("/api/categories")
def get_categories():
    connection = get_connection()

    categories = connection.execute(
        "SELECT DISTINCT category FROM facilities ORDER BY category"
    ).fetchall()

    connection.close()

    return jsonify({
        "categories": [row["category"] for row in categories]
    })
@app.route("/api/facilities/<int:facility_id>")
def get_facility(facility_id):
    connection = get_connection()

    facility = connection.execute(
        "SELECT * FROM facilities WHERE id = ?",
        (facility_id,)
    ).fetchone()

    connection.close()

    if facility is None:
        return jsonify({"error": "Facility not found"}), 404

    return jsonify(dict(facility))
@app.route("/api/locations")
def get_locations():
    connection = get_connection()

    locations = connection.execute(
        "SELECT id, name FROM facilities ORDER BY name"
    ).fetchall()

    connection.close()

    return jsonify({
        "locations": [dict(location) for location in locations]
    })

@app.route("/api/route/<start>/<end>")
def get_route(start, end):
    start = start.replace("-", " ")
    end = end.replace("-", " ")

    try:
        result = shortest_path(start, end)

        if result is None:
            return jsonify({"error": "No route found"}), 404

        if "error" in result:
            return jsonify(result), 400

        return jsonify(result)

    except (ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)