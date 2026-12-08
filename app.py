import sqlite3
from flask import Flask, render_template, request, redirect 

app = Flask(__name__)

@app.route("/",methods=["GET","POST"])
def home():
    if request.method=="POST":
        name=request.form['name']
        email=request.form["email"]
        conn=sqlite3.connect("database.db")
        conn.execute("INSERT INTO Users(name,email) VALUES(?,?)",(name,email))
        conn.commit() 
        conn.close()
        return redirect("/")
    conn=sqlite3.connect("database.db")
    users=conn.execute("SELECT * FROM Users").fetchall()
    conn.close()
    return render_template("index.html", people=users )

@app.route("/delete/<int:user_id>")
def delete(user_id):
   conn=sqlite3.connect("Database.db")
   conn.execute("DELETE FROM USERS WHERE id=?",(user_id,))
   conn.commit()
   conn.close()
   return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)