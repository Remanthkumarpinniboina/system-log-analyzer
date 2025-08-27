
from flask import Flask, render_template, request, jsonify
import mysql.connector
import datetime

app = Flask(__name__)

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "yourpassword",
    "database": "logs_db",
    "port": 3306
}

def get_db():
    return mysql.connector.connect(**db_config)

@app.route("/")
def index():
    q = request.args.get("q")
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    if q:
        cur.execute("SELECT * FROM system_logs WHERE message LIKE %s ORDER BY timestamp DESC", (f"%{q}%",))
    else:
        cur.execute("SELECT * FROM system_logs ORDER BY timestamp DESC LIMIT 50")
    rows = cur.fetchall()
    conn.close()
    return render_template("index.html", logs=rows, query=q)

@app.route("/api/logs")
def api_logs():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM system_logs ORDER BY timestamp DESC LIMIT 100")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
