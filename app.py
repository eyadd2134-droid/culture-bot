
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html lang="ar" dir="rtl">
    <head>
    <meta charset="UTF-8">
    <title>بوت الثقافة</title>
    </head>
    <body style="text-align:center;font-family:Arial;background:#eee;padding:30px">
    <h1>بوت حل أسئلة الثقافة</h1>
    <h3>الصف الأول الثانوي والثاني الثانوي</h3>
    <p>أهلاً بك في بوت الثقافة التعليمية</p>
    <textarea id="q" placeholder="اكتب السؤال هنا" style="width:90%;height:100px"></textarea>
    <br><br>
    <button onclick="alert('سيتم ربط خدمة الإجابة في الخطوة القادمة')">حل السؤال</button>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
