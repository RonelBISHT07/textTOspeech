import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

# 1. Open file dialog to choose a PDF
book = askopenfilename()


pdfReader = PyPDF2.PdfReader(book)
pages = len(pdfReader.pages) 
player = pyttsx3.init()
for num in range(0, pages):
    page = pdfReader.pages[num]
    text = page.extract_text()
    player.say(text)
    player.runAndWait()
