from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",       # MySQL server (use "127.0.0.1" if needed)
        user="root",            # your MySQL username
        password="Bhanu@0422", # your MySQL password
        database="taskmanager"  # the DB we created
    )
    return conn

@app.route("/")
def home():
    return render_template("index.html")

# Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    tasks = [{"id": row[0], "task_name": row[1], "status": row[2]} for row in c.fetchall()]
    conn.close()
    return jsonify(tasks)

# Add task
@app.route("/add", methods=["POST"])
def add_task():
    data = request.get_json()
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("INSERT INTO tasks (task_name, status) VALUES (%s, %s)", (data["task_name"], "pending"))
    conn.commit()
    conn.close()
    return jsonify({"message": "Task added!"})

# Delete task
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_task(id):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Task deleted!"})

if __name__ == "__main__":
    app.run(debug=True)
