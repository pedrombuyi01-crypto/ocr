import pytesseract
from PIL import Image
from datetime import datetime
import os

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

caminho=input("digite o caminho:")
lingua=input("digite a lingua :")

if not os.path.exists("Upload") :
    os.makedirs("Upload")
if(caminho !="" and lingua !=""):
        
        imagen= Image.open(caminho)
        texto= pytesseract.image_to_string(imagen,lang=lingua)
        nome_ficheiro = datetime.now().strftime("Upload/documento_%Y%m%d_%H%M%S.txt")
        with open(nome_ficheiro,"w",encoding="UTF-8") as ficheiro:
            ficheiro.write(texto)
        print("feito")
else:
    print("preencha todos os campos ")

