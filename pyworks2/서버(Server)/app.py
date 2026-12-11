from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)
posts = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        posts.append({
            'name': request.form['name'],
            'msg': request.form['msg'],
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    return render_template('home.html', posts=posts)

app.run(debug=True)