from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def conectar():
    return sqlite3.connect("base_datos.db")

def obtener_personas():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM personas")
    datos = cursor.fetchall()
    conexion.close()
    return datos

def agregar_persona(nombre, edad, email):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO personas (nombre, edad, email) VALUES (?, ?, ?)",
                   (nombre, edad, email))
    conexion.commit()
    conexion.close()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        email = request.form["email"]

        if nombre:
            agregar_persona(nombre, edad, email)

        return redirect("/")

    personas = obtener_personas()
    return render_template("index.html", personas=personas)

@app.route("/eliminar/<int:id>")
def eliminar(id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM personas WHERE id = ?", (id,))
    conexion.commit()
    conexion.close()
    
    return redirect("/")

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conexion = conectar()
    cursor = conexion.cursor()

    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        email = request.form["email"]

        cursor.execute(
            "UPDATE personas SET nombre=?, edad=?, email=? WHERE id=?",
            (nombre, edad, email, id)
        )
        conexion.commit()
        conexion.close()

        return redirect("/")

    # GET → mostrar datos actuales
    cursor.execute("SELECT * FROM personas WHERE id = ?", (id,))
    persona = cursor.fetchone()
    conexion.close()

    return render_template("editar.html", persona=persona)

@app.route("/ver/<int:id>")
def ver(id):
    conexion = conectar()
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM personas WHERE id = ?", (id,))
    persona = cursor.fetchone()
    
    conexion.close()

    return render_template("ver.html", persona=persona)

if __name__ == "__main__":
    app.run(debug=True)