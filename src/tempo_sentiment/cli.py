from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import analyze_dataset
from .reporting import write_bar_chart_svg, write_report_js


def build_parser() -> argparse.ArgumentParser:
  parser = argparse.ArgumentParser(description="Bangun ulang analisis sentimen Instagram Tempo.")
  parser.add_argument("--input", required=True, help="Path CSV komentar.")
  parser.add_argument("--output", default="out", help="Folder output laporan.")
  return parser


def main() -> int:
  parser = build_parser()
  args = parser.parse_args()

  output_dir = Path(args.output)
  report = analyze_dataset(args.input, output_dir)
  write_report_js(output_dir / "report.json", output_dir / "report.js")
  write_bar_chart_svg("Distribusi Prediksi Model", report["model_distribution"], output_dir / "model-distribution.svg")
  write_bar_chart_svg("Distribusi Label Bootstrap", report["bootstrap_distribution"], output_dir / "bootstrap-distribution.svg")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
