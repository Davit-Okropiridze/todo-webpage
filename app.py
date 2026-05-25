from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []


@app.route("/")
def home():
    filter_type = request.args.get("filter", "all")

    if filter_type == "active":
        filtered_tasks = [t for t in tasks if not t["done"]]
    elif filter_type == "completed":
        filtered_tasks = [t for t in tasks if t["done"]]
    else:
        filtered_tasks = tasks

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        all_tasks=tasks,
        current_filter=filter_type
    )


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")

    if title:
        tasks.insert(0, {
            "id": len(tasks) + 1,
            "title": title,
            "done": False
        })

    return redirect(url_for("home"))


@app.route("/toggle/<int:task_id>")
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)


