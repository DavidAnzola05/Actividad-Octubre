from flask import Flask, jsonify, request

app_DAAC = Flask(__name__)

productos_DAAC = [
    {"id_DAAC": 1, "nombre_DAAC": "Laptop DAAC", "precio_DAAC": 1200},
    {"id_DAAC": 2, "nombre_DAAC": "Mouse DAAC", "precio_DAAC": 25},
    {"id_DAAC": 3, "nombre_DAAC": "Teclado DAAC", "precio_DAAC": 75}
]

@app_DAAC.route('/productos_DAAC', methods=['GET'])
def get_productos_DAAC():
    return jsonify(productos_DAAC)

@app_DAAC.route('/productos_DAAC/<int:producto_id_DAAC>', methods=['GET'])
def get_producto_DAAC(producto_id_DAAC):
    producto_encontrado_DAAC = next((p for p in productos_DAAC if p['id_DAAC'] == producto_id_DAAC), None)
    if producto_encontrado_DAAC:
        return jsonify(producto_encontrado_DAAC)
    return jsonify({"mensaje_DAAC": "Producto no encontrado"}), 404

@app_DAAC.route('/productos_DAAC', methods=['POST'])
def add_producto_DAAC():
    nuevo_producto_DAAC = request.get_json()
    if not nuevo_producto_DAAC or 'nombre_DAAC' not in nuevo_producto_DAAC or 'precio_DAAC' not in nuevo_producto_DAAC:
        return jsonify({"mensaje_DAAC": "Datos de producto incompletos"}), 400
    nuevo_producto_DAAC['id_DAAC'] = len(productos_DAAC) + 1
    productos_DAAC.append(nuevo_producto_DAAC)
    return jsonify(nuevo_producto_DAAC), 201

if __name__ == '__main__':
    app_DAAC.run(debug=True)
