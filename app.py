from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/get_user')
def get_user():
    user_id = request.args.get('id')
    # 连接数据库
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    
    
    query = f"SELECT username, email FROM users WHERE id = {user_id}"
    
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return str(result)
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=True)
