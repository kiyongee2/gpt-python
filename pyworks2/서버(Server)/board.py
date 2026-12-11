from flask import Flask, render_template_string, request, redirect
from datetime import datetime

app = Flask(__name__)
posts = []

PAGE = """
<h1>우리반 방명록</h1>
<form method="post">
    이름: <input type="text" name="name" required>
    메시지: <input type="text" name="msg" required>
    <input type="submit" value="등록">
</form>
<p>지금까지 {{ posts|length }}개의 글이 있습니다.</p>
<ul>
  {% for post in posts %}
    <li>
      <strong>{{ post.name }}</strong> - {{ post.time }}
      <p>{{ post.msg }}</p>
    </li>
  {% endfor %}
</ul>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        posts.append({
            'name': request.form['name'],
            'msg': request.form['msg'],
            'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
        return redirect('/')
    # return render_template_string(open('templates/home.html').read(), posts=posts)
    return render_template_string(PAGE, posts=posts)

app.run(debug=True)