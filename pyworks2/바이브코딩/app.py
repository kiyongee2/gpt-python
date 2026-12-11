from datetime import datetime

from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

# 방명록은 메모리의 리스트에 저장하므로 서버를 종료하면 사라집니다.
entries = []

# 별도의 HTML 파일 없이 한 파일에서 화면을 보여 줍니다.
PAGE = """
<!doctype html>
<html lang="ko">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>방명록</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 40px auto; padding: 0 16px; }
        label { display: block; margin-top: 16px; }
        input, textarea { box-sizing: border-box; width: 100%; padding: 8px; margin-top: 6px; }
        button { margin-top: 12px; padding: 8px 18px; cursor: pointer; }
        article { border-top: 1px solid #ddd; padding: 16px 0; }
        time { color: #666; font-size: 0.9em; }
        .message { white-space: pre-wrap; overflow-wrap: anywhere; }
        .error { color: #b00020; }
    </style>
</head>
<body>
    <h1>방명록</h1>
    <form method="post">
        <label for="name">이름</label>
        <input id="name" name="name" value="{{ name }}" required>
        <label for="message">한마디</label>
        <textarea id="message" name="message" rows="3" required>{{ message }}</textarea>
        {% if error %}<p class="error" role="alert">{{ error }}</p>{% endif %}
        <button type="submit">남기기</button>
    </form>

    <h2>남겨진 글</h2>
    {% for entry in entries %}
        <article>
            <strong>{{ entry.name }}</strong>
            <time>{{ entry.time }}</time>
            <p class="message">{{ entry.message }}</p>
        </article>
    {% else %}
        <p>아직 남겨진 글이 없습니다.</p>
    {% endfor %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def guestbook():
    if request.method == "POST":
        # 입력값의 앞뒤 공백을 제거하고 빈 글은 저장하지 않습니다.
        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()
        if not name or not message:
            return render_template_string(
                PAGE, entries=entries, name=name, message=message,
                error="이름과 한마디를 모두 입력해 주세요.",
            ), 400

        # 리스트의 맨 앞에 넣어 최신 글이 위에 보이도록 합니다.
        entries.insert(0, {
            "name": name,
            "message": message,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
        # 새로고침할 때 같은 글이 다시 등록되지 않도록 이동합니다.
        return redirect(url_for("guestbook"))

    return render_template_string(PAGE, entries=entries, name="", message="", error="")


if __name__ == "__main__":
    app.run()
