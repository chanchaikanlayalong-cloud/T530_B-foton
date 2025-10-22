from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

# ตั้งค่าการเชื่อมต่อฐานข้อมูล
db_config = {
    "host": "18.139.8.146",
    "user": "onelink",
    "password": "onelink123",
    "database": "oldb",
    "charset": "utf8mb4"
}

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    imei_search = ""
    if request.method == 'POST':
        imei_search = request.form['imei']
        conn = pymysql.connect(**db_config)
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        sql = """
            SELECT * FROM T530_foton
            WHERE IMEI = %s
            ORDER BY server_time DESC
        """
        cursor.execute(sql, (imei_search,))
        results = cursor.fetchall()
        cursor.close()
        conn.close()

    return render_template('index.html', results=results, imei_search=imei_search)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)