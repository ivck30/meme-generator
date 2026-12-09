# Meme Generator

Spletna aplikacija za generiranje memov v Python-u (Flask, Pillow).
Uporabnik naloži, vpiše zgornje in spodnje besedilo, aplikacija pa ustvari meme in ga prikaže v brskalniku.

## Zagon z Dockerjem

```
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```
Aplikacija je dostopna na http://localhost:5000

Avtor: Iva Plavec
