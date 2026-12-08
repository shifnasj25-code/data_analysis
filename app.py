
from flask import Flask, render_template
import sqlite3
app = Flask(__name__)


@app.route('/')
def home():
    con=sqlite3.connect("demo.db")
    cur=con.cursor()
    cur.execute("select * from first")
    data=cur.fetchall()
    con.close()
    return render_template('index.html',data=data)

if __name__ == '__main__':
    app.run(debug=True)
