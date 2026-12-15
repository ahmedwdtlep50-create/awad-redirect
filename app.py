import os
import random
from flask import Flask, render_template_string

app = Flask(__name__)

BOT_USERNAME = "aboawadhackbot"
CODE_PREFIX = "AWAD"

PAGE_TEMPLATE = """
<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>جاري التحويل للبوت</title>
  <meta http-equiv="refresh" content="1;url={{ target_url }}">
  <style>
    body {
      font-family: Arial, sans-serif;
      background: #0f172a;
      color: #f8fafc;
      text-align: center;
      padding: 40px 20px;
      margin: 0;
    }
    .card {
      max-width: 420px;
      margin: 0 auto;
      background: #1e293b;
      padding: 28px 20px;
      border-radius: 16px;
      box-shadow: 0 10px 25px rgba(0,0,0,0.35);
    }
    .code {
      direction: ltr;
      display: inline-block;
      margin: 14px 0;
      padding: 10px 14px;
      background: #0f172a;
      border: 1px solid #334155;
      border-radius: 10px;
      font-family: monospace;
      font-size: 16px;
      color: #38bdf8;
    }
    .btn {
      display: inline-block;
      margin-top: 14px;
      padding: 12px 22px;
      background: #0ea5e9;
      color: #ffffff;
      text-decoration: none;
      border-radius: 10px;
      font-weight: bold;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2>تم إتمام الاختصار بنجاح</h2>
    <p>تم توليد رمز التحقق الخاص بك تلقائياً:</p>
    <div class="code">{{ code }}</div>
    <div>
      <a class="btn" href="{{ target_url }}">الذهاب إلى تيليجرام الآن</a>
    </div>
  </div>
</body>
</html>
"""


def make_awad_code() -> str:
    digits = "".join(str(random.randint(0, 9)) for _ in range(12))
    return f"{CODE_PREFIX}{digits}"


@app.get("/")
@app.get("/go")
def go():
    code = make_awad_code()
    target_url = f"https://t.me/{BOT_USERNAME}?start=verify_{code}"
    return render_template_string(PAGE_TEMPLATE, code=code, target_url=target_url)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
