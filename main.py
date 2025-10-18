import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

# Ask user to select a PDF file at runtime
book = askopenfilename(
    title="Select a PDF file to read",
    filetypes=[("PDF Files", "*.pdf")]
)

if not book:
    print("❌ No file selected. Exiting...")
    exit()

# Read the selected PDF
pdfreader = PyPDF2.PdfReader(book)

# Initialize the text-to-speech engine
player = pyttsx3.init()
player.setProperty('rate', 150)  # speed of speech

# Optional: choose voice (male/female)
voices = player.getProperty('voices')
player.setProperty('voice', voices[0].id)

# Read and speak each page
for i, page in enumerate(pdfreader.pages):
    text = page.extract_text()
    if text:
        print(f"📖 Reading page {i + 1} of {len(pdfreader.pages)}...")
        player.say(text)
        player.runAndWait()
    else:
        print(f"⚠️ Page {i + 1} has no readable text (might be an image).")

print("✅ Finished reading the entire PDF!")
