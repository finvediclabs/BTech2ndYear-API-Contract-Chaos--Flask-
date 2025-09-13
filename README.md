# BTech2ndYear-API-Contract-Chaos--Flask-

## Project Overview
This project demonstrates common API contract bugs using a Flask backend and a minimal frontend.

### Bugs Introduced
1. **CORS Misconfiguration**
   - Only `Access-Control-Allow-Origin` and `Access-Control-Allow-Methods` are set, and only for specific methods.
   - **How to fix:** Use the `flask-cors` package and configure CORS properly for all endpoints and methods.

2. **Wrong Status Codes**
   - GET returns 201, errors return 200, DELETE returns 202 instead of correct codes.
   - **How to fix:** Return standard HTTP status codes (200 for success, 404 for not found, 204 for delete, etc.).

3. **Schema Mismatch**
   - API responses use different field names/types than expected (`courseId`, `title`, `credit_hours` as strings, omits `code`).
   - **How to fix:** Ensure API responses match the documented schema and frontend expectations.

4. **Stale Swagger/OpenAPI Documentation**
   - `openapi.yaml` does not match actual API responses.
   - **How to fix:** Update Swagger/OpenAPI docs to reflect the real API contract.

## How to Run
1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Start the Flask server:
   ```powershell
   python app/app.py
   ```
3. Open `app/frontend.html` in your browser to test the frontend.

## How to Fix the Bugs
- See the bug list above for specific fixes.
- Update backend code and documentation as needed.
- Test with the frontend and API tools (e.g., Postman) to verify fixes.