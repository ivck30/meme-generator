import os
import io
import base64
import socket
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

def dodaj_tekst(slika, zgornji, spodnji):
    draw = ImageDraw.Draw(slika)
    sirina, visina = slika.size
    velikost = max(20, sirina // 10)
    font = ImageFont.load_default(size=velikost)
    obroba = max(2, velikost // 15)

    def narisi(tekst, zgoraj):
        if not tekst:
            return
        tekst = tekst.upper()

        vrstice, trenutna = [], ""
        for beseda in tekst.split():
            poskus = (trenutna + " " + beseda).strip()
            if draw.textlength(poskus, font=font) <= sirina * 0.95:
                trenutna = poskus
            else:
                if trenutna:
                    vrstice.append(trenutna)
                trenutna = beseda
        if trenutna:
            vrstice.append(trenutna)

        visina_vrstice = velikost + obroba * 2
        y = 10 if zgoraj else visina - visina_vrstice * len(vrstice) - 10

        for vrstica in vrstice:
            x = (sirina - draw.textlength(vrstica, font=font)) / 2
            draw.text((x, y), vrstica, font=font, fill="white",stroke_width=obroba, stroke_fill="black")
            y += visina_vrstice

    narisi(zgornji, zgoraj=True)
    narisi(spodnji, zgoraj=False)

@app.route("/", methods=["GET", "POST"])
def index():
    meme = None
    napaka = None

    if request.method == "POST":
        datoteka = request.files.get("slika")
        if not datoteka or datoteka.filename == "":
            napaka = "Izberi sliko"
        else:
            slika = Image.open(datoteka.stream).convert("RGB")
            dodaj_tekst(slika, request.form.get("zgornji", ""), request.form.get("spodnji", ""))

            buf = io.BytesIO()
            slika.save(buf, format="PNG")
            meme = base64.b64encode(buf.getvalue()).decode()

    v_dockerju = os.path.exists("/.dockerenv")
    return render_template("index.html", meme=meme, napaka=napaka, v_dockerju=v_dockerju, kontejner=socket.gethostname())

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)