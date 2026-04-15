from flask import Flask, render_template, url_for
import os

# 這裡加入 template_folder 設定，確保 Flask 知道去哪找 HTML
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')

@app.route('/')
def index():
    return render_template('index.html')

# 給 Vercel 用的進入點
app = app 

if __name__ == '__main__':
    app.run(debug=True)