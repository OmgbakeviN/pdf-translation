import fitz  # PyMuPDF
from deep_translator import GoogleTranslator
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from tqdm import tqdm

# === CONFIGURATION ===
INPUT_PDF = "Spirits_Are_Forever_With_You.pdf"   # ton PDF original
OUTPUT_PDF = "Spirits_Are_Forever_With_You_FR.pdf"  # le PDF traduit final

# === ÉTAPE 1 : Extraction du texte du PDF ===
print("📖 Extraction du texte depuis le PDF...")
doc = fitz.open(INPUT_PDF)
pages_text = [page.get_text("text") for page in doc]
doc.close()

# === ÉTAPE 2 : Traduction page par page ===
print("🌍 Traduction des pages en français (cela peut prendre un peu de temps)...")

translated_pages = []
translator = GoogleTranslator(source='en', target='fr')

for page_text in tqdm(pages_text, desc="Traduction en cours"):
    # Découper si la page est trop longue
    chunks = [page_text[i:i+4500] for i in range(0, len(page_text), 4500)]
    translated_text = ""
    for chunk in chunks:
        try:
            translated_chunk = translator.translate(chunk)
            translated_text += translated_chunk + "\n"
        except Exception as e:
            print(f"⚠ Erreur de traduction sur un passage : {e}")
            translated_text += chunk  # garde le texte original en cas d’échec
    translated_pages.append(translated_text)

# === ÉTAPE 3 : Création du nouveau PDF traduit ===
print("📝 Génération du PDF traduit...")

def create_translated_pdf(translated_pages, output_path):
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    for page_text in translated_pages:
        y = height - 50
        lines = page_text.split("\n")

        for line in lines:
            line = line.strip()
            if not line:
                continue
            # couper les lignes longues pour ne pas sortir de la page
            while len(line) > 100:
                c.drawString(50, y, line[:100])
                line = line[100:]
                y -= 15
                if y < 50:
                    c.showPage()
                    y = height - 50
            c.drawString(50, y, line)
            y -= 15
            if y < 50:
                c.showPage()
                y = height - 50

        c.showPage()

    c.save()

create_translated_pdf(translated_pages, OUTPUT_PDF)

print(f"✅ Traduction terminée avec succès ! Le fichier est enregistré sous : {OUTPUT_PDF}")