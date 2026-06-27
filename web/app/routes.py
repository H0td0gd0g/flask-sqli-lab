from flask import render_template, request, session, current_app, redirect
from app import vulnapp
import pymysql

# connect db

def connect_db():
    for i in range(10):
        try:
            return pymysql.connect(
                host=current_app.config["DB_HOST"],
                user=current_app.config["DB_USER"],
                password=current_app.config["DB_PASSWORD"],
                database="flask_db",
                cursorclass=pymysql.cursors.DictCursor
            )
        except pymysql.Error:
            continue
    raise Exception("DB connect Error")

# routing

@vulnapp.route("/")
def index():
    return render_template('index.html')

@vulnapp.route("/login", methods=["GET", "POST"])
def test():
    if request.method == "GET":  
        return render_template('login.html')
    if request.method =="POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = connect_db()
        try:
            with conn.cursor() as cursor:
                # unsafe code
                query = f"select id, username from users where username = '{username}' and password = '{password}';"
                cursor.execute(query)
                # safe code
                # query = "SELECT id, username FROM users WHERE username = %s AND password = %s;"
                # cursor.execute(query, (username, password))
                
                #true or falske
                # dict
                flag = cursor.fetchone()
        finally:
            conn.close()
        if flag:
            session["username"] = flag["username"]
            return redirect("/dashbord")
        else:
            return render_template("login.html", error = "Invalid username or password")

@vulnapp.route("/writeup")
def test2():
    return render_template('writeup.html')

@vulnapp.route("/dashbord")
def dashbord():
    if "username" in session:
        return render_template("dashbord.html")
    else:
        return redirect("/login")