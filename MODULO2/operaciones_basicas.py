
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>Operaciones matemáticas con Flask</h1>
    <a href="/suma">Suma</a><br>
    <a href="/resta">Resta</a><br>
    <a href="/division">División</a><br>
    <a href="/multiplicar">Multiplicación</a>
    """

@app.route("/suma")
def sumar():
    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2

    return f"""
    <h1>Suma de dos números con Flask y Jinja</h1>
    <h2>{numero1} + {numero2} = {resultado}</h2>
    <a href="/">Regresar al inicio</a>
    """

@app.route("/resta")
def resta():
    numero1 = 5
    numero2 = 3
    resultado = numero1 - numero2

    return f"""
    <h1>Resta de dos números con Flask y Jinja</h1>
    <h2>{numero1} - {numero2} = {resultado}</h2>
    <a href="/">Regresar al inicio</a>
    """

@app.route("/division")
def division():
    numero1 = 5
    numero2 = 3
    resultado = numero1 / numero2

    return f"""
    <h1>División de dos números con Flask y Jinja</h1>
    <h2>{numero1} / {numero2} = {resultado}</h2>
    <a href="/">Regresar al inicio</a>
    """

@app.route("/multiplicar")
def multiplicar():
    numero1 = 5
    numero2 = 3
    resultado = numero1 * numero2

    return f"""
    <h1>Multiplicación de dos números con Flask y Jinja</h1>
    <h2>{numero1} * {numero2} = {resultado}</h2>
    <a href="/">Regresar al inicio</a>
    """

if __name__ == "__main__":
    app.run(debug=True)
