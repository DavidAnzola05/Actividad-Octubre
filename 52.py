from flask import Flask, jsonify, request
from flask_jwt_extended import create_access_token, JWTManager, jwt_required, get_jwt_identity

app_DAAC = Flask(__name__)
app_DAAC.config["JWT_SECRET_KEY"] = "clave_super_secreta_DAAC"
jwt_DAAC = JWTManager(app_DAAC)

usuarios_DAAC = {
    "david": {"password": "pass123"},
    "alejandro": {"password": "pass456"},
    "anzola": {"password": "pass789"}
}

@app_DAAC.route("/login_DAAC", methods=["POST"])
def login_DAAC():
    usuario = request.json.get("usuario", None)
    contrasena = request.json.get("contrasena", None)
    if usuario not in usuarios_DAAC or usuarios_DAAC[usuario]["password"] != contrasena:
        return jsonify({"mensaje_DAAC": "Usuario o contraseña incorrectos"}), 401
    token_acceso_DAAC = create_access_token(identity=usuario)
    return jsonify(token_acceso_DAAC=token_acceso_DAAC)

@app_DAAC.route("/protected_DAAC", methods=["GET"])
@jwt_required()
def protected_DAAC():
    usuario_actual_DAAC = get_jwt_identity()
    return jsonify(usuario_logueado_DAAC=usuario_actual_DAAC), 200

if __name__ == "__main__":
    app_DAAC.run(debug=True)
