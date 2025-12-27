from flask import Flask, request, jsonify
from flask_cors import CORS
from ultralytics import YOLO
import cv2
import numpy as np
import base64
import os

app = Flask(__name__)
CORS(app)

# Charger le modèle YOLO (chemin absolu demandé)
# Utiliser le fichier `best.pt` présent à la racine du projet
MODEL_PATH = r"E:\Diagnostique_Dentaire\best.pt"

if not os.path.exists(MODEL_PATH):
    print(f"Warning: modèle introuvable à: {MODEL_PATH}")

model = None
try:
    model = YOLO(MODEL_PATH)
except Exception as e:
    print(f"Erreur lors du chargement du modèle: {e}")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Récupérer l'image depuis la requête
        if 'image' not in request.files:
            return jsonify({'error': 'Aucune image fournie'}), 400
        
        file = request.files['image']
        
        # Lire l'image
        file_bytes = np.frombuffer(file.read(), np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        
        if img is None:
            return jsonify({'error': 'Image invalide'}), 400
        
        # Faire la prédiction avec un seuil de confiance bas
        results = model(img, conf=0.15, iou=0.45)
        
        # Dessiner les résultats sur l'image
        annotated_img = results[0].plot()
        
        # Convertir l'image annotée en base64
        _, buffer = cv2.imencode('.jpg', annotated_img)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        # Extraire les détections
        detections = []
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for i, box in enumerate(boxes):
                    detection = {
                        'class': result.names[int(box.cls[0])],
                        'confidence': float(box.conf[0]),
                        'bbox': box.xyxy[0].tolist()
                    }
                    detections.append(detection)
        
        return jsonify({
            'success': True,
            'image': f'data:image/jpeg;base64,{img_base64}',
            'detections': detections,
            'total_detections': len(detections)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    # Indique si le modèle a bien été chargé
    return jsonify({'status': 'ok', 'model_loaded': model is not None})

if __name__ == '__main__':
    print(f"Chargement du modèle depuis: {MODEL_PATH}")
    print("Serveur démarré sur http://localhost:5000")
    app.run(debug=True, port=5000)
