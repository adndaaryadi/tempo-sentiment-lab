from __future__ import annotations

import re
import string
import unicodedata


URL_RE = re.compile(r"https?://\S+|www\.\S+")
TAG_RE = re.compile(r"[@#]\w+")
HTML_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")
PUNCT_TABLE = str.maketrans({symbol: " " for symbol in string.punctuation})


def _strip_non_text(value: str) -> str:
  normalized = unicodedata.normalize("NFKD", value)
  return "".join(char if unicodedata.category(char)[0] != "C" else " " for char in normalized)


def clean_text(value: str) -> str:
  text = _strip_non_text(value.lower())
  text = URL_RE.sub(" ", text)
  text = HTML_RE.sub(" ", text)
  text = TAG_RE.sub(" ", text)
  text = text.translate(PUNCT_TABLE)
  text = re.sub(r"\b\w*\d\w*\b", " ", text)
  text = "".join(char if char.isascii() or char.isalpha() or char.isspace() else " " for char in text)
  text = SPACE_RE.sub(" ", text).strip()
  return text


def tokenize(value: str) -> list[str]:
  cleaned = clean_text(value)
  return [token for token in cleaned.split(" ") if token]
