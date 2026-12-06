
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Love Login ❤️</title>
<style>
body {
    background: linear-gradient(135deg, #ff758c, #ff7eb3);
    font-family: Arial;
    text-align: center;
    padding-top: 100px;
}
.box {
    background: white;
    padding: 35px;
    border-radius: 20px;
    width: 280px;
    margin: auto;
    box-shadow: 0 5px 25px #aa4466;
}
input, button {
    padding: 12px;
    margin: 10px;
    border-radius: 10px;
    border: 1px solid pink;
}
button {
    background: #ff4081;
    color: white;
    cursor: pointer;
}
h2 { color: #ff4081; }
</style>
</head>
<body>
<div class="box">
<h1>❤️ Love Login ❤️</h1>
<form method="POST">
<input name="username" placeholder="Enter your name" required>
<br>
<button type="submit">LOGIN</button>
</form>
<h2>{{ result }}</h2>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        name = request.form["username"].strip()

        if name.lower() == "ajay":
            result = "Ajay ❤️ Unga Lover Sarmila! 💕"
        else:
            result = "Nee Single da 😂💔"

    return render_template_string(HTML, result=result)
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
