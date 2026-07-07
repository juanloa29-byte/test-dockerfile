from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>App Web Demo</title>
    <style>
        body {
            font-family: Arial;
            background: #f4f6f9;
            padding: 40px;
        }
        .card {
            background: white;
            padding: 20px;
            max-width: 500px;
            margin: auto;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.15);
            text-align: center;
        }
        h1 { color: #2c3e50; }
        p { color: #555; }
    </style>
</head>
<body>
    <div class="card">
        <h1>🚀 App Web de Pruebas</h1>
        <p>Aplicación simple en Flask</p>
        <p>Corriendo dentro de Docker</p>
        <p>Ideal para laboratorio</p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
