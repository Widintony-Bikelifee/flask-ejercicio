from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

#Lista de tareas en memoria
tareas = [
    {"texto": "Aprender Flask", "completada": False},
    {"texto": "Crear mi primera app web", "completada": True},
]

@app.route("/")
def home():
    return render_template("index.html", tareas=tareas)

@app.route("/agregar", methods=["POST"])
def agregar():
    nueva_tarea = request.form.get("tarea")
    if nueva_tarea:
        tareas.append({"texto": nueva_tarea, "completada": False})
    return redirect(url_for("home"))

@app.route("/eliminar/<int:indice>")
def eliminar(indice):
    if 0 <= indice < len(tareas):
        tareas.pop(indice)
    return redirect(url_for("home"))

@app.route("/completar/<int:indice>")
def completar(indice):
    if 0 <= indice < len(tareas):
        tareas[indice]["completada"] = not tareas[indice]["completada"]
    return redirect(url_for("home"))

if __name__ == "__main__":
    print(">> Iniciando servidor Flask...<<")
    app.run(debug=True)
