from flask import Flask, request, jsonify 
from transformers import pipeline

app = Flask(__name__)

text_generator = pipeline("text-generation", model = "gpt2")

@app.route("/generate-text", methods=["POST"])
def generate_text():
    try:
        data = request.get_json()
        prompt = data.get("prompt", "Hello World")
        result = text_generator(prompt, max_length=50, num_return_sequences=1)
        return jsonify({"generated_text": result[0]["generated_text"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
if __name__ == "__main__":
    app.run(port=5001, debug=True)