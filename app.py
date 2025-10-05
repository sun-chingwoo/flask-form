import sqlite3
from flask import Flask,render_template,request

app = Flask(__name__)

def init_db():
        conn=sqlite3.connect("datab.db")
        c=conn.cursor()
        c.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                age INT NOT NULL,
                year INT NOT NULL,
                gender TEXT NOT NULL        
            )''')
        conn.commit()
        conn.close()
        print("database created")

init_db()



@app.route("/")
def index():
    return render_template("index.html")

@app.route("/registered",methods=["POST"])
def registered():
    name=request.form.get("name")
    email=request.form.get("email")
    age=request.form.get("age")
    year=request.form.get("year")
    gender=request.form.get("gender")
    
    conn=sqlite3.connect("datab.db")
    c=conn.cursor()
    c.execute("INSERT INTO users (name,email,age,year,gender) VALUES(?,?,?,?,?)",(name,email,int(age),int(year),gender))
    conn.commit()
    conn.close()
    return render_template("registered.html",name=name)

@app.route("/users")
def users():
    conn=sqlite3.connect("datab.db")
    c=conn.cursor()
    c.execute("SELECT * FROM users")
    rows=c.fetchall()
    conn.close()

    return render_template("users.html",users=rows)