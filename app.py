from flask import Flask, request

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
  <title>Calculatrice Flask</title>
  <style>
    body { font-family: Arial; text-align: center; margin-top: >
    input, button { padding: 8px; margin: 5px; font-size: 16px;>
  </style>
</head>
<body>
  <h1> Mini Calculatrice Flask</h1>
  <form method="POST">
    <input type="text" name="expression" placeholder="Ex: 2+3*5>
    <button type="submit">Calculer</button>
  </form>
  <h2>Résultat : {{result}}</h2>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def calculatrice():
    result = ""
    if request.method == 'POST':
        expression = request.form['expression']
        try:
            result = eval(expression)
        except Exception as e:
            result = f"Erreur : {e}"
    return html.replace("{{result}}", str(result))

if __name__ == '__main__':
    app.run(debug=True)

