from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tempo_sentiment.naive_bayes import MultinomialNaiveBayes, classification_metrics


class NaiveBayesTests(unittest.TestCase):
  def test_model_predicts_seen_patterns(self) -> None:
    docs = [
      ["tempo", "keren", "semangat"],
      ["solid", "dukung", "tempo"],
      ["babi", "parah", "intimidasi"],
      ["tikus", "jelek", "parah"],
      ["tempo", "berita"],
      ["akun", "tempo", "upload"],
    ]
    labels = ["positif", "positif", "negatif", "negatif", "netral", "netral"]
    model = MultinomialNaiveBayes().fit(docs, labels)
    predictions = model.predict([["tempo", "dukung"], ["parah", "babi"], ["tempo", "upload"]])
    self.assertEqual(predictions, ["positif", "negatif", "netral"])

  def test_classification_metrics_shape(self) -> None:
    metrics = classification_metrics(
      ["positif", "negatif", "netral"],
      ["positif", "negatif", "positif"],
    )
    self.assertIn("accuracy", metrics)
    self.assertIn("macro_f1", metrics)
    self.assertIn("per_class", metrics)


if __name__ == "__main__":
  unittest.main()
