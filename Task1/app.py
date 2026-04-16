from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator, single_detection
import re

app = Flask(__name__)

SUPPORTED_LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
# e.g. {'english': 'en', 'french': 'fr', ...}

@app.route("/")
def home():
    return render_template("translator.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "").strip()
    src  = data.get("src", "auto")
    tgt  = data.get("tgt", "en")

    if not text:
        return jsonify({"translation": "", "detected": None})

    try:
        translator = GoogleTranslator(source=src, target=tgt)
        translation = translator.translate(text)
        
        detected = None
        if src == "auto":
            try:
                detected = single_detection(text, api_key=None)  # uses lingua by default
            except Exception:
                detected = translator.detect(text) if hasattr(translator, "detect") else None

        return jsonify({"translation": translation, "detected": detected})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/languages")
def languages():
    langs = GoogleTranslator().get_supported_languages(as_dict=True)
    # Return as list of {name, code}
    result = [{"name": k.title(), "code": v} for k, v in langs.items()]
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)