from flask import Flask, render_template

app = Flask(__name__)

# Тимчасова база даних для меню
MENU_ITEMS = [
    {"name": "Рамен з яловичиною", "category": "Супи", "price": 240, "desc": "Насичений бульйон, локшина власного виробництва, мариноване яйце, яловичина.", "image":"images.jfif"},
    {"name": "Том Ям з креветками", "category": "Супи", "price": 290, "desc": "Гостро-кислий тайський суп на кокосовому молоці з тигровими креветками.", "image":"imagess.jfif"},
    {"name": "Рол Філадельфія", "category": "Суші та роли", "price": 310, "desc": "Класичний рол зі свіжим лососем, крем-сиром та авокадо.", "image":"image.jfif"},
    {"name": "Локшина Пад Тай", "category": "Гарячі страви", "price": 220, "desc": "Рисова локшина з куркою, паростками сої, арахісом та фірмовим соусом.", "image":"imag.jfif"},
    {"name": "Гедза зі свининою", "category": "Закуски", "price": 160, "desc": "Смажені японські пельмені з соєво-імбирним соусом.", "image":"img.jfif"}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/menu")
def menu():
    return render_template("menu.html", items=MENU_ITEMS)

@app.route("/contacts")
def contacts():
    return render_template("contacts.html")

if __name__ == "__main__":
    app.run(debug=True)
