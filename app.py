import sqlite3
from flask import Flask, request

app = Flask(__name__)

def get_user_data(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Vulnérabilité : injection SQL
    query = "SELECT * FROM users WHERE username = '" + username + "';"
    cursor.execute(query)
    data = cursor.fetchall()
    conn.close()
    return data

@app.route('/user')
def user_info():
    username = request.args.get('username')
    return str(get_user_data(username))

if __name__ == '__main__':
    app.run(debug=True)
