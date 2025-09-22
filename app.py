from flask import Flask, request, jsonify
import whisper
import tempfile

app = Flask(__name__)
model = whisper.load_model("base")  # Puedes usar "tiny", "small", "medium", "large"

@app.route('/transcribe', methods=['POST'])
def transcribe():
    file = request.files['file']
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        file.save(temp.name)
        result = model.transcribe(temp.name)
    return jsonify({'text': result['text']})