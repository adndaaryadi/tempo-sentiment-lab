from pathlib import Path
import json
import shutil
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tempo_sentiment.pipeline import analyze_dataset


class PipelineTests(unittest.TestCase):
  def test_analyze_dataset_writes_outputs(self) -> None:
    sample = ROOT / "tests" / "sample.csv"
    output_dir = ROOT / "tests" / "tmp-output"
    sample.write_text(
      "\n".join(
        [
          "text;sender",
          "Tempo tetap semangat;akun1",
          "Ini intimidasi parah;akun2",
          "Tempo upload berita baru;akun3",
          "Salut buat Tempo;akun4",
          "Babi banget tindakan ini;akun5",
          "Komentarnya ramai;akun6",
        ]
      ),
      encoding="utf-8",
    )
    try:
      report = analyze_dataset(sample, output_dir, seed=7, test_ratio=0.34)
      self.assertEqual(report["dataset"]["record_count"], 6)
      self.assertTrue((output_dir / "report.json").exists())
      self.assertTrue((output_dir / "predictions.csv").exists())
      parsed = json.loads((output_dir / "report.json").read_text(encoding="utf-8"))
      self.assertIn("evaluation", parsed)
    finally:
      sample.unlink(missing_ok=True)
      shutil.rmtree(output_dir, ignore_errors=True)


if __name__ == "__main__":
  unittest.main()
