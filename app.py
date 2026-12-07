from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

app = Flask(__name__)

app.secret_key = "clave123"

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"

usuarios = {
    "Fabricio": {"password": "101308", "rol": "administrador"},
    "Angel": {"password": "1327", "rol": "estudiante"}
}

class Usuario(UserMixin):

    def __init__(self, username, rol):

        self.id = username

        self.rol = rol

@login_manager.user_loader
def cargar_usuario(user_id):

    if user_id in usuarios:

        return Usuario(user_id, usuarios[user_id]["rol"])

    return None

@app.route("/login", methods=["GET", "POST"])

def login():

    if request.method == "POST":

        nombre = request.form["usuario"]

        password = request.form["password"]

        if nombre in usuarios and usuarios[nombre]["password"] == password:

            usuario = Usuario(nombre, usuarios[nombre]["rol"])

            login_user(usuario)

            return redirect(url_for("inicio"))

        return "Usuario o contraseña incorrectos"

    return render_template("login.html")

@app.route("/")
@login_required

def inicio():

    return render_template("inicio.html")

@app.route("/admin")

@login_required

def admin():

    if current_user.rol != "administrador":

        return "Acceso denegado: no tienes permisos"

    return render_template("admin.html")

@app.route("/salir")

@login_required

def salir():

    logout_user()

    return redirect(url_for("login"))

if __name__ == "__main__":

    app.run(debug=True)