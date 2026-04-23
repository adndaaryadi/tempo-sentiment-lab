from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tempo_sentiment.io import read_comment_csv
from tempo_sentiment.pipeline import bootstrap_label
from tempo_sentiment.preprocess import clean_text, tokenize


class PreprocessTests(unittest.TestCase):
  def test_clean_text_removes_noise(self) -> None:
    text = "Halo @tempo! cek https://contoh.id #berita <b>mantap</b> 123"
    self.assertEqual(clean_text(text), "halo cek mantap")

  def test_bootstrap_label_maps_sentiment(self) -> None:
    self.assertEqual(bootstrap_label("Tempo tetap semangat dan keren"), "positif")
    self.assertEqual(bootstrap_label("Ini intimidasi parah dan babi"), "negatif")
    self.assertEqual(bootstrap_label("Tempo kembali upload berita"), "netral")

  def test_tokenize_returns_words(self) -> None:
    self.assertEqual(tokenize("Tempo tetap kuat!"), ["tempo", "tetap", "kuat"])

  def test_read_comment_csv_strips_sender_noise(self) -> None:
    path = ROOT / "tests" / "fixtures.csv"
    path.write_text("text;sender\nhalo;user,,,,\n", encoding="utf-8")
    try:
      rows = read_comment_csv(path)
      self.assertEqual(rows[0].sender, "user")
    finally:
      path.unlink(missing_ok=True)


if __name__ == "__main__":
  unittest.main()
