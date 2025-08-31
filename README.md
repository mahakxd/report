# report
A Tkinter-based desktop application that helps patients understand their medical reports in simple, everyday language. The app accepts PDFs or images of medical reports, extracts the text, and uses the Gemini API to provide a structured explanation.
✨ Features

📄 Upload Medical Reports (PDF, JPG, PNG, JPEG)

🔎 Automatic Text Extraction using pdfplumber (for PDFs) and pytesseract (for images)

🤖 AI-Powered Explanations with Gemini API

🎨 User-Friendly Interface with navy blue & off-white theme

📝 Formatted Output including:

Patient Name (if available)

Summary of Findings (simplified medical terms)

Conclusion (highlighted for clarity)

What it Means (everyday language explanation)

🛠️ Tech Stack

Python

Tkinter – GUI framework

pdfplumber – Extract text from PDFs

PIL (Pillow) – Handle image formats

pytesseract – OCR for scanned reports

Requests – API communication

Gemini API – Medical report explanations

🚀 How It Works

Upload your medical report (PDF/image).

The app extracts text from the file.

Text is sent to the Gemini API for processing.

Results are displayed in a clear, structured, and easy-to-read format.

📷 UI Preview

Title screen with “Medical Report Explainer” header.

Upload button for selecting reports.

Scrollable text area displaying the explanation.

Patient’s name in bold, conclusion highlighted in gold, and findings neatly formatted.

⚡ Future Improvements

Add multi-language support for explanations.

Provide downloadable summaries in PDF format.

Enable batch processing of multiple reports.
