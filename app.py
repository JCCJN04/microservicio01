from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
import json

app = Flask(__name__)
CORS(app)  # Habilitar CORS para permitir peticiones desde el frontend

# Configuración de Ollama
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "deepseek-coder"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/respuesta')
def respuesta():
    return jsonify({'mensaje': 'Hola'})

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'Mensaje requerido'}), 400
        
        # Preparar la petición para Ollama
        ollama_payload = {
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "stream": False
        }
        
        # Hacer petición a Ollama
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=ollama_payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.status_code == 200:
            ollama_response = response.json()
            ai_message = ollama_response.get('message', {}).get('content', 'No se pudo obtener respuesta')
            
            return jsonify({
                'success': True,
                'response': ai_message,
                'model': MODEL_NAME
            })
        else:
            return jsonify({
                'error': f'Error al conectar con Ollama: {response.status_code}',
                'details': response.text
            }), 500
            
    except requests.exceptions.ConnectionError:
        return jsonify({
            'error': 'No se pudo conectar con Ollama. Asegúrate de que esté ejecutándose en localhost:11434'
        }), 503
    except Exception as e:
        return jsonify({
            'error': f'Error interno del servidor: {str(e)}'
        }), 500

@app.route('/api/models', methods=['GET'])
def get_models():
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
        if response.status_code == 200:
            models = response.json()
            return jsonify(models)
        else:
            return jsonify({'error': 'No se pudieron obtener los modelos'}), 500
    except Exception as e:
        return jsonify({'error': f'Error al obtener modelos: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)