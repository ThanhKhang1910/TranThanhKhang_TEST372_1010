from flask import Flask, render_template, request, json, jsonify
from cipher.playfair import PlayfairCipher

app = Flask(__name__)

# --- Page Routes ---

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/playfair")
def playfair():
    return render_template('playfair.html')


# --- Playfair Cipher POST Handlers ---

@app.route("/playfair/creatematrix", methods=['POST'])
def playfair_creatematrix():
    key = request.form['inputKeyMatrix']
    playfair = PlayfairCipher()
    matrix = playfair.create_playfair_matrix(key)
    matrix_str = "<br>".join([" ".join(row) for row in matrix])
    return f"key: {key}<br>matrix:<br>{matrix_str}"

@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    playfair = PlayfairCipher()
    matrix = playfair.create_playfair_matrix(key)
    encrypted_text = playfair.playfair_encrypt(text, matrix)
    return f"text: {text}<br>key: {key}<br>encrypted text: {encrypted_text}"

@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    playfair = PlayfairCipher()
    matrix = playfair.create_playfair_matrix(key)
    decrypted_text = playfair.playfair_decrypt(text, matrix)
    return f"text: {text}<br>key: {key}<br>decrypted text: {decrypted_text}"

# --- Playfair API JSON Handlers ---

@app.route("/api/playfair/creatematrix", methods=['POST'])
def api_playfair_creatematrix():
    data = request.json
    key = data['key']
    playfair = PlayfairCipher()
    playfair_matrix = playfair.create_playfair_matrix(key)
    return jsonify({"playfair_matrix": playfair_matrix})

@app.route("/api/playfair/encrypt", methods=['POST'])
def api_playfair_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = data['key']
    playfair = PlayfairCipher()
    playfair_matrix = playfair.create_playfair_matrix(key)
    encrypted_text = playfair.playfair_encrypt(plain_text, playfair_matrix)
    return jsonify({'encrypted_text': encrypted_text})

@app.route("/api/playfair/decrypt", methods=['POST'])
def api_playfair_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = data['key']
    playfair = PlayfairCipher()
    playfair_matrix = playfair.create_playfair_matrix(key)
    decrypted_text = playfair.playfair_decrypt(cipher_text, playfair_matrix)
    return jsonify({'decrypted_text': decrypted_text})


# --- Main Function ---

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
