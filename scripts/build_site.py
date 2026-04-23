from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from tempo_sentiment.reporting import write_bar_chart_svg, write_report_js


def main() -> int:
  report_path = ROOT / "out" / "report.json"
  if not report_path.exists():
    raise SystemExit("out/report.json belum ada. Jalankan build_report.py dulu.")

  assets_dir = ROOT / "web" / "assets"
  assets_dir.mkdir(parents=True, exist_ok=True)
  write_report_js(report_path, assets_dir / "report.js")

  import json

  report = json.loads(report_path.read_text(encoding="utf-8"))
  write_bar_chart_svg("Distribusi Prediksi Model", report["model_distribution"], assets_dir / "model-distribution.svg")
  write_bar_chart_svg("Distribusi Label Bootstrap", report["bootstrap_distribution"], assets_dir / "bootstrap-distribution.svg")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
