from __future__ import annotations

import csv
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


@dataclass(slots=True)
class CommentRecord:
  text: str
  sender: str
  cleaned_text: str = ""
  bootstrap_label: str = ""
  model_prediction: str = ""

  def to_dict(self) -> dict[str, str]:
    return asdict(self)


def _clean_sender(sender: str) -> str:
  return sender.strip().rstrip(",")


def read_comment_csv(path: str | Path) -> list[CommentRecord]:
  records: list[CommentRecord] = []
  with Path(path).open(encoding="utf-8-sig", newline="") as handle:
    reader = csv.DictReader(handle, delimiter=";")
    for row in reader:
      text = (row.get("text") or "").strip()
      sender = _clean_sender(row.get("sender") or "")
      if not text:
        continue
      records.append(CommentRecord(text=text, sender=sender))
  return records


def write_predictions_csv(path: str | Path, records: Iterable[CommentRecord]) -> None:
  path = Path(path)
  path.parent.mkdir(parents=True, exist_ok=True)
  with path.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(
      handle,
      fieldnames=[
        "text",
        "sender",
        "cleaned_text",
        "bootstrap_label",
        "model_prediction",
      ],
    )
    writer.writeheader()
    for record in records:
      writer.writerow(record.to_dict())
