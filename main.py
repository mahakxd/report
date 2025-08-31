import tkinter as tk
from tkinter import filedialog, scrolledtext
from PIL import Image
import pdfplumber
import pytesseract
import requests
import re
GEMINI_API_KEY = "xxxx"

def clean_text(text):
    """Remove markdown symbols like *, **, _, __, backticks."""
    if not text:
        return ""
    text = re.sub(r'(\*|_){1,3}', '', text)
    text = re.sub(r'`+', '', text)
    return text

def get_explanation(report_text):
    url = "yy"
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": GEMINI_API_KEY
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"""
Explain the following medical report clearly for a patient. Structure your response like this:

Patient Name: [Extract if available]
Summary of Findings: [Explain each key finding in simple terms]
Conclusion: [Give a clear final conclusion]
What it Means: [Explain in everyday language what this implies]

Medical Report:
{report_text}
"""
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        response_json = response.json()

        if response_json and "candidates" in response_json and len(response_json["candidates"]) > 0:
            candidate = response_json["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"] and len(candidate["content"]["parts"]) > 0:
                return candidate["content"]["parts"][0]["text"]
        return "No explanation received from Gemini API."
    except requests.exceptions.RequestException as e:
        return f"API request failed: {str(e)}"
def extract_text(file_path):
    try:
        if file_path.lower().endswith(".pdf"):
            text = ""
            with pdfplumber.open(file_path) as pdf:
                for i, page in enumerate(pdf.pages, start=1):
                    page_text = page.extract_text()
                    if page_text:
                        text += f"--- Page {i} ---\n{page_text}\n\n"
            return text.strip()
        else:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            return text.strip()
    except Exception as e:
        return f"Failed to read file: {str(e)}"
def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("PDF and Images", "*.pdf *.png *.jpg *.jpeg")])
    if file_path:
        output_text.configure(state='normal')
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, "🕒 Processing file, please wait...\n")
        root.update()

        try:
            report_text = extract_text(file_path)
            if not report_text or report_text.startswith("Failed"):
                output_text.delete(1.0, tk.END)
                output_text.insert(tk.END, f"❌ {report_text}")
                return

            explanation = get_explanation(report_text)
            if not explanation:
                explanation = "No explanation received from Gemini API."

            output_text.delete(1.0, tk.END)
            format_and_display(explanation)
            output_text.configure(state='disabled')

        except Exception as e:
            output_text.delete(1.0, tk.END)
            output_text.insert(tk.END, f"❌ An unexpected error occurred: {str(e)}")
def format_and_display(text):
    text = clean_text(text)
    lines = text.splitlines()
    for line in lines:
        line_strip = line.strip()
        if line_strip.lower().startswith("patient name:"):
            output_text.insert(tk.END, f"{line_strip}\n", "patient_name")
        elif line_strip.lower().startswith("conclusion:"):
            output_text.insert(tk.END, f"{line_strip}\n", "conclusion")
        elif line_strip.lower().startswith("summary of findings:") or line_strip.lower().startswith("what it means:"):
            output_text.insert(tk.END, f"{line_strip}\n", "heading")
        else:
            output_text.insert(tk.END, f"{line_strip}\n")
root = tk.Tk()
root.title("Medical Report Explainer")
root.geometry("850x750")
root.configure(bg="#0A1F44") 
top_frame = tk.Frame(root, bg="#0A1F44")
top_frame.pack(pady=15)

title_label = tk.Label(top_frame, text="Medical Report Explainer", bg="#0A1F44", fg="#F8F8FF",
                       font=("Helvetica", 26, "bold"))
title_label.pack()

subtitle_label = tk.Label(top_frame, text="Upload your medical report to get a detailed, easy-to-understand explanation",
                          bg="#0A1F44", fg="#B0C4DE", font=("Helvetica", 12, "italic"))
subtitle_label.pack(pady=5)

btn_frame = tk.Frame(root, bg="#0A1F44")
btn_frame.pack(pady=10)

upload_btn = tk.Button(btn_frame, text="📄 Upload Medical Report", command=upload_file,
                       bg="#F8F8FF", fg="#0A1F44", font=("Helvetica", 14, "bold"),
                       padx=15, pady=7, relief="raised", bd=3, activebackground="#E0E0E0")
upload_btn.pack()

text_frame = tk.Frame(root, bg="#0A1F44")
text_frame.pack(pady=15, fill="both", expand=True)

output_text = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, width=95, height=35,
                                        bg="#F8F8FF", fg="#0A1F44", font=("Helvetica", 12))
output_text.pack(fill="both", expand=True)
output_text.configure(state='normal')
output_text.tag_configure("patient_name", font=("Helvetica", 16, "bold"), foreground="#0A1F44")
output_text.tag_configure("heading", font=("Helvetica", 14, "bold"), foreground="#0A1F44")
output_text.tag_configure("conclusion", font=("Helvetica", 14, "bold"), background="#FFD700", foreground="#0A1F44")

footer_label = tk.Label(root, text="Powered by Gemini API", bg="#0A1F44", fg="#F8F8FF",
                        font=("Helvetica", 10, "italic"))
footer_label.pack(pady=10)

root.mainloop()
