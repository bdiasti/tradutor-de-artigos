import requests
from docx import Document
from docx.shared import Inches
import os
import uuid

# Azure AI Translator configuration
subscription_key = os.environ.get("TRANSLATOR_KEY", "")
endpoint = os.environ.get("TRANSLATOR_ENDPOINT", "https://api.cognitive.microsofttranslator.com")
location = os.environ.get("TRANSLATOR_REGION", "")
target_language = os.environ.get("TARGET_LANGUAGE", "pt-br")

INPUT_FILE = os.environ.get("INPUT_FILE", "input/document.docx")
OUTPUT_FILE = os.environ.get("OUTPUT_FILE", "output/document_translated.docx")


def translator_document(text, target_language):
    path = '/translate'
    constructed_url = endpoint + path

    params = {
        'api-version': '3.0',
        'from': 'en',
        'to': [target_language],
    }

    headers = {
        'Ocp-Apim-Subscription-Key': subscription_key,
        'Ocp-Apim-Subscription-Region': location,
        'Content-Type': 'application/json',
        'X-ClientTraceId': str(uuid.uuid4()),
    }

    body = [{'text': text}]

    response = requests.post(constructed_url, params=params, headers=headers, json=body)
    response.raise_for_status()

    result = response.json()
    return result[0]['translations'][0]['text']


def translate_docx(input_path, output_path):
    doc = Document(input_path)
    output_doc = Document()

    for para in doc.paragraphs:
        if para.text.strip():
            translated = translator_document(para.text, target_language)
            new_para = output_doc.add_paragraph(translated)
            new_para.style = para.style
        else:
            output_doc.add_paragraph()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    output_doc.save(output_path)
    print(f"Translation complete! Saved to: {output_path}")


if __name__ == "__main__":
    print(f"Translating '{INPUT_FILE}' to {target_language}...")
    translate_docx(INPUT_FILE, OUTPUT_FILE)
