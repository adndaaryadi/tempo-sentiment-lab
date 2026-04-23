from __future__ import annotations

import json
from pathlib import Path


def write_report_js(report_path: str | Path, output_path: str | Path) -> None:
  report = json.loads(Path(report_path).read_text(encoding="utf-8"))
  payload = "window.TEMPO_SENTIMENT_REPORT = " + json.dumps(report, ensure_ascii=False, indent=2) + ";\n"
  output_path = Path(output_path)
  output_path.parent.mkdir(parents=True, exist_ok=True)
  output_path.write_text(payload, encoding="utf-8")


def write_bar_chart_svg(title: str, values: dict[str, int], output_path: str | Path) -> None:
  width = 860
  height = 420
  bar_width = 180
  spacing = 80
  max_value = max(values.values()) if values else 1
  colors = {
    "positif": "#156f5d",
    "netral": "#c27c1a",
    "negatif": "#8b1e3f",
  }

  bars = []
  for index, (label, value) in enumerate(values.items()):
    x = 90 + index * (bar_width + spacing)
    bar_height = int((value / max_value) * 220)
    y = 310 - bar_height
    color = colors.get(label, "#2f4858")
    bars.append(
      f'<rect x="{x}" y="{y}" width="{bar_width}" height="{bar_height}" rx="18" fill="{color}" />'
      f'<text x="{x + bar_width / 2}" y="{y - 12}" fill="#122033" font-size="20" text-anchor="middle">{value}</text>'
      f'<text x="{x + bar_width / 2}" y="345" fill="#122033" font-size="22" text-anchor="middle">{label.title()}</text>'
    )

  svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="#f7f1e5" rx="28"/>
  <text x="48" y="64" fill="#122033" font-size="34" font-family="Segoe UI, sans-serif" font-weight="700">{title}</text>
  <line x1="70" y1="310" x2="790" y2="310" stroke="#122033" stroke-width="2"/>
  {"".join(bars)}
</svg>
"""
  output_path = Path(output_path)
  output_path.parent.mkdir(parents=True, exist_ok=True)
  output_path.write_text(svg, encoding="utf-8")
