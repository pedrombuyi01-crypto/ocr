from flask import Flask, render_template, request, send_file
import pytesseract
from PIL import Image
import os
from datetime import datetime
import shutil

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'Templates'), static_folder=os.path.join(os.path.dirname(__file__), 'static'))

tesseract_path = shutil.which('tesseract')
if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path

if not os.path.exists("Upload"):
    os.makedirs("Upload")

historico = []

@app.route('/')
def index():
    return render_template('index.html', historico=historico)

@app.route('/ocr', methods=['POST'])
def ocr():
    imagem = request.files['imagem']
    lingua = request.form['lingua']
    
    img = Image.open(imagem)
    texto = pytesseract.image_to_string(img, lang=lingua)
    
    nome_ficheiro = datetime.now().strftime("Upload/documento_%Y%m%d_%H%M%S.txt")
    with open(nome_ficheiro, "w", encoding="UTF-8") as ficheiro:
        ficheiro.write(texto)
    
    historico.append({
        "ficheiro": nome_ficheiro,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })
    
    return render_template('index.html', texto=texto, ficheiro=nome_ficheiro, historico=historico)

@app.route('/download/<path:nome>')
def download(nome):
    return send_file(os.path.abspath(nome), as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)