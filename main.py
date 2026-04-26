from flask import Flask, render_template, request
import mysql.connector

mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='your_password',
    database='pythonlogin',
)
Mydbcursor = mydb.cursor()
Mydb = mydb.cursor()

app = Flask(__name__)

@app.route('/pythonlogin/', methods=['GET', 'POST'])
def login():
    return render_template('gptlogin.html')

@app.route('/gotoreg/', methods=['GET', 'POST'])
def register():
    sapid = request.form.get('id')
    name = request.form.get('name')
    phone = request.form.get('phone')
    uname = request.form.get('uname')
    pword = request.form.get('pword')
    Mydbcursor.execute("insert into user_details values(%s,%s,%s)", (sapid, name, phone))
    Mydbcursor.execute("insert into credentials values(%s,%s,%s)", (sapid, uname, pword))
    mydb.commit()
    return render_template('registered.html')

@app.route('/gotohome/', methods=['GET', 'POST'])
def homepage():
    username = request.form.get('username')
    password = request.form.get('password')
    Mydbcursor.execute("select * from credentials where username=%s and password=%s", (username, password))
    f = Mydbcursor.fetchone()
    if f is not None:
        Mydb.execute('select * from items')
        d = Mydb.fetchall()
        return render_template('Homenew.html', data=d)
    else:
        return render_template('error.html')

app.run(debug=True)
