from pathlib import Path
import json
import shutil
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tempo_sentiment.reporting import write_bar_chart_svg, write_report_js


class ReportingTests(unittest.TestCase):
  def test_report_assets_written(self) -> None:
    tmp = ROOT / "tests" / "tmp-reporting"
    tmp.mkdir(parents=True, exist_ok=True)
    report_path = tmp / "report.json"
    report_path.write_text(json.dumps({"ok": True}), encoding="utf-8")
    try:
      write_report_js(report_path, tmp / "report.js")
      write_bar_chart_svg("Judul", {"positif": 1, "netral": 2, "negatif": 3}, tmp / "chart.svg")
      self.assertTrue((tmp / "report.js").exists())
      self.assertTrue((tmp / "chart.svg").exists())
    finally:
      shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
  unittest.main()
