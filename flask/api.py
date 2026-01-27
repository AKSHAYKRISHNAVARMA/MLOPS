from flask import Flask, jsonify, request

app = Flask(__name__)

##Initial data
tasks = [
    {'id': 1, 'title': 'Buy groceries', 'completed': False},
    {'id': 2, 'title': 'Read a book', 'completed': True}
]
@app.route("/")
def home():
    return "<h1>Welcome to the Task Manager API</h1>"

##Get : retrieve all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify({'tasks': tasks})

##get: retrieve a specific task by id
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = next((task for task in tasks if task['id'] == task_id), None)
    if task:
        return jsonify(task)
    return jsonify({'message': 'Task not found'}), 404 

##post : create a new task
@app.route("/tasks", methods=["POST"])
def create_task():
    if not request.json or 'title' not in request.json:
        return jsonify({'message': 'Title is required'}), 400
    new_task = {
        'id': tasks[-1]['id'] + 1 if tasks else 1,
        'title': request.json['title'],
        'completed': False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

##PUT : update an existing task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = next((task for task in tasks if task['id'] == task_id), None)
    if not task:
        return jsonify({'message': 'Task not found'}), 404
    if not request.json:
        return jsonify({'message': 'No data provided'}), 400
    task['title'] = request.json.get('title', task['title'])
    task['completed'] = request.json.get('completed', task['completed'])
    return jsonify(task)

##DELETE : delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return jsonify({'message': 'Task deleted'})

if __name__=="__main__":
    app.run(debug=True)