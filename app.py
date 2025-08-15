from flask import Flask, request, jsonify
from flask_cors import CORS
from stl import mesh
import tempfile
import os

app = Flask(__name__)
CORS(app)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    uploaded_file = request.files["file"]
    density = float(request.form.get("density", 1.24))  # g/cm³ default for PLA

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        uploaded_file.save(tmp.name)
        tmp_path = tmp.name

    try:
        model_mesh = mesh.Mesh.from_file(tmp_path)
        volume_mm3 = abs(model_mesh.get_mass_properties()[0])  # in mm³
        volume_cm3 = volume_mm3 / 1000.0  # convert mm³ → cm³
        weight_g = volume_cm3 * density
        weight_kg = weight_g / 1000.0

        return jsonify({
            "volume_cm3": volume_cm3,
            "weight_kg": weight_kg
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Backend is running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
