from flask import Flask, render_template, request

app = Flask(__name__)

DIRECTIONS = ["Python", "Web-разработка", "Тестирование"]

applications = []


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    name = request.form.get("username", "").strip()
    age_text = request.form.get("age", "").strip()
    direction = request.form.get("direction", "")
    goal = request.form.get("goal", "").strip()

    if not name:
        return render_template("index.html", error="Введите имя.")

    if len(goal) < 5:
        return render_template(
            "index.html",
            error="Цель должна содержать минимум 5 символов."
        )

    try:
        age = int(age_text)
    except ValueError:
        return render_template(
            "index.html",
            error="Возраст должен быть числом."
        )

    if age < 14 or age > 100:
        return render_template(
            "index.html",
            error="Возраст должен быть от 14 до 100 лет."
        )

    if direction not in DIRECTIONS:
        return render_template(
            "index.html",
            error="Выберите направление из списка."
        )

    applications.append({
        "name": name,
        "age": age,
        "direction": direction,
        "goal": goal
    })

    return render_template(
        "result.html",
        name=name,
        age=age,
        direction=direction,
        goal=goal
    )


@app.route("/applications")
def show_applications():
    return render_template(
        "applications.html",
        applications=applications
    )


if __name__ == "__main__":
    app.run(debug=True)