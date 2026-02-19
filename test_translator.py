import unittest
from unittest.mock import patch, MagicMock
import os
import tempfile

# Set env vars before importing translator (avoids module-level side effects)
os.environ.setdefault("TRANSLATOR_KEY", "fake-key")
os.environ.setdefault("TRANSLATOR_REGION", "eastus2")
os.environ.setdefault("TARGET_LANGUAGE", "pt-br")

from translator import translator_document, translate_docx


class TestTranslatorDocument(unittest.TestCase):

    @patch("translator.requests.post")
    def test_returns_translated_text(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"translations": [{"text": "Olá mundo", "to": "pt-br"}]}
        ]
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response

        result = translator_document("Hello world", "pt-br")
        self.assertEqual(result, "Olá mundo")

    @patch("translator.requests.post")
    def test_request_url_is_correct(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"translations": [{"text": "Texto traduzido", "to": "pt-br"}]}
        ]
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response

        translator_document("Some text", "pt-br")

        call_args = mock_post.call_args
        self.assertIn("/translate", call_args[0][0])

    @patch("translator.requests.post")
    def test_headers_contain_required_keys(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"translations": [{"text": "Traduzido", "to": "pt-br"}]}
        ]
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response

        translator_document("Test", "pt-br")

        headers = mock_post.call_args[1]["headers"]
        self.assertIn("Ocp-Apim-Subscription-Key", headers)
        self.assertIn("Ocp-Apim-Subscription-Region", headers)
        self.assertIn("X-ClientTraceId", headers)
        self.assertIn("Content-Type", headers)

    @patch("translator.requests.post")
    def test_to_param_is_list(self, mock_post):
        mock_response = MagicMock()
        mock_response.json.return_value = [
            {"translations": [{"text": "Texto", "to": "pt-br"}]}
        ]
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response

        translator_document("Text", "pt-br")

        params = mock_post.call_args[1]["params"]
        self.assertIsInstance(params["to"], list)
        self.assertEqual(params["to"], ["pt-br"])

    @patch("translator.translator_document")
    def test_translate_docx_creates_output(self, mock_translate):
        mock_translate.return_value = "Parágrafo traduzido"

        from docx import Document
        with tempfile.TemporaryDirectory() as tmpdir:
            input_path = os.path.join(tmpdir, "input.docx")
            output_path = os.path.join(tmpdir, "output", "result.docx")

            doc = Document()
            doc.add_paragraph("Hello world")
            doc.add_paragraph("This is a test")
            doc.save(input_path)

            translate_docx(input_path, output_path)

            self.assertTrue(os.path.exists(output_path))
            out_doc = Document(output_path)
            self.assertEqual(len(out_doc.paragraphs), 2)


if __name__ == "__main__":
    unittest.main()
