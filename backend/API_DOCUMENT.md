JNNCE Campus Navigation System

Backend API Documentation

Base URL: "http://127.0.0.1:5000"

1. Home API

- Method: GET
- URL: "/"
- Purpose: Checks whether the backend is running.

2. Get All Facilities

- Method: GET
- URL: "/api/facilities"
- Purpose: Returns all available facilities.

3. Get Facility by ID

- Method: GET
- URL: "/api/facilities/1"
- Purpose: Returns details of a particular facility.

4. Search Facilities

- Method: GET
- URL: "/api/search?q=library"
- Purpose: Searches facilities by name or category.

5. Get Categories

- Method: GET
- URL: "/api/categories"
- Purpose: Returns available facility categories.

6. Get Locations

- Method: GET
- URL: "/api/locations"
- Purpose: Returns campus location names.

7. Find Shortest Route

- Method: GET
- URL: "/api/route/Main-Gate/Main-Block"
- Purpose: Calculates the shortest route using Dijkstra's algorithm.

Technology: Python, Flask, Flask-CORS, SQLite (planned integration), Dijkstra's Algorithm.