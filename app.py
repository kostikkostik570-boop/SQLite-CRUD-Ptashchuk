from flask import Flask, render_template, request, redirect, url_for
import database_connector as db

app = Flask(__name__)
db.create_db_table()


@app.route("/")
def index():
    items = db.get_all_items()
    return render_template("index.html", items=items)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        priority = request.form["priority"]
        status = request.form["status"]
        db.insert_item(title, description, priority, status)
        return redirect(url_for("index"))
    return render_template("form.html", item=None, action="Додати завдання")


@app.route("/edit/<int:item_id>", methods=["GET", "POST"])
def edit(item_id):
    item = db.get_item_by_id(item_id)
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        priority = request.form["priority"]
        status = request.form["status"]
        db.update_item(item_id, title, description, priority, status)
        return redirect(url_for("index"))
    return render_template("form.html", item=item, action="Редагувати завдання")


@app.route("/delete/<int:item_id>")
def delete(item_id):
    db.delete_item(item_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)