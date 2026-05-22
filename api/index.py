from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Configuración de URLs de APIs (asumiremos que están desplegadas)
SERVICES = {
    "downloader": "https://ytdl-api.vercel.app",
    "tts": "https://gpt-tts-api.vercel.app",
    "image": "https://nano-image-api.vercel.app",
    "music": "https://aura-music-web.vercel.app"
}

@app.route('/api/generate-music', methods=['POST'])
def generate_music():
    data = request.json
    response = requests.post(f"{SERVICES['music']}/api/generate", json=data)
    return jsonify(response.json())

@app.route('/api/download', methods=['POST'])
def download():
    data = request.json
    response = requests.post(f"{SERVICES['downloader']}/mp3", json=data)
    return jsonify(response.json())

@app.route('/')
def home():
    return app.send_static_file('index.html')

if __name__ == '__main__':
    app.run(debug=True)
