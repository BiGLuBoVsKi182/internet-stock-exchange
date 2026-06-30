from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            price INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()


# ---------------- MAIN PAGE ----------------
@app.route("/")
def index():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    conn.close()

    html = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Биржа заказов</title>

        <style>
            body {
                font-family: Arial;
                background: #f4f6f8;
                margin: 0;
            }

            .header {
                background: #1e88e5;
                color: white;
                padding: 20px;
                text-align: center;
                font-size: 24px;
                font-weight: bold;
            }

            .container {
                width: 900px;
                margin: 20px auto;
            }

            .top-bar {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 20px;
            }

            .btn {
                background: #1e88e5;
                color: white;
                padding: 10px 15px;
                text-decoration: none;
                border-radius: 6px;
            }

            .btn:hover {
                background: #1565c0;
            }

            .card {
                background: white;
                padding: 15px;
                margin-bottom: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }

            .title {
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 5px;
            }

            .desc {
                color: #555;
                margin-bottom: 10px;
            }

            .price {
                font-weight: bold;
                color: #2e7d32;
            }

            .button {
                margin-top: 10px;
                padding: 8px 12px;
                background: #43a047;
                color: white;
                border-radius: 6px;
                border: none;
                cursor: pointer;
            }

            .button:hover {
                background: #2e7d32;
            }
        </style>
    </head>

    <body>

    <div class="header">
        💼 Интернет-биржа заказов
    </div>

    <div class="container">

        <div class="top-bar">
            <h2>Доступные заказы</h2>
            <a class="btn" href="/create">+ Создать заказ</a>
        </div>

        {% for order in orders %}
        <div class="card">
            <div class="title">{{ order[1] }}</div>
            <div class="desc">{{ order[2] }}</div>
            <div class="price">💰 {{ order[3] }} руб.</div>
            <button class="button">Откликнуться</button>
        </div>
        {% endfor %}

    </div>

    </body>
    </html>
    """

    return render_template_string(html, orders=orders)


# ---------------- CREATE PAGE ----------------
@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        price = request.form["price"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO orders (title, description, price)
            VALUES (?, ?, ?)
        """, (title, description, price))

        conn.commit()
        conn.close()

        return redirect("/")

    html = """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Создать заказ</title>

        <style>
            body {
                font-family: Arial;
                background: #f4f6f8;
                margin: 0;
            }

            .header {
                background: #1e88e5;
                color: white;
                padding: 20px;
                text-align: center;
                font-size: 24px;
            }

            .form-box {
                width: 400px;
                margin: 40px auto;
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }

            input {
                width: 100%;
                padding: 10px;
                margin-top: 5px;
                margin-bottom: 15px;
                border-radius: 6px;
                border: 1px solid #ccc;
            }

            button {
                width: 100%;
                padding: 10px;
                background: #1e88e5;
                color: white;
                border: none;
                border-radius: 6px;
                cursor: pointer;
            }

            button:hover {
                background: #1565c0;
            }

            a {
                display: block;
                text-align: center;
                margin-top: 10px;
                color: #1e88e5;
                text-decoration: none;
            }
        </style>
    </head>

    <body>

    <div class="header">Создание заказа</div>

    <div class="form-box">
        <form method="post">

            <label>Название</label>
            <input name="title">

            <label>Описание</label>
            <input name="description">

            <label>Цена</label>
            <input name="price">

            <button type="submit">Создать</button>
        </form>

        <a href="/">← Назад</a>
    </div>

    </body>
    </html>
    """

    return render_template_string(html)


if __name__ == "__main__":
    app.run(debug=True)