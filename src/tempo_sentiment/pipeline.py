from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from .io import CommentRecord, read_comment_csv, write_predictions_csv
from .lexicon import NEGATIVE_PHRASES, NEGATIVE_TOKENS, POSITIVE_PHRASES, POSITIVE_TOKENS
from .naive_bayes import MultinomialNaiveBayes, classification_metrics
from .preprocess import clean_text, tokenize


def bootstrap_label(text: str) -> str:
  cleaned = clean_text(text)
  positive_score = sum(1 for phrase in POSITIVE_PHRASES if phrase in cleaned)
  negative_score = sum(1 for phrase in NEGATIVE_PHRASES if phrase in cleaned)
  tokens = cleaned.split()
  positive_score += sum(1 for token in tokens if token in POSITIVE_TOKENS)
  negative_score += sum(1 for token in tokens if token in NEGATIVE_TOKENS)
  if positive_score > negative_score:
    return "positif"
  if negative_score > positive_score:
    return "negatif"
  return "netral"


def _stratified_split(records: list[CommentRecord], test_ratio: float, seed: int) -> tuple[list[CommentRecord], list[CommentRecord]]:
  buckets: dict[str, list[CommentRecord]] = defaultdict(list)
  for record in records:
    buckets[record.bootstrap_label].append(record)

  rng = random.Random(seed)
  train: list[CommentRecord] = []
  test: list[CommentRecord] = []

  for label_records in buckets.values():
    shuffled = label_records[:]
    rng.shuffle(shuffled)
    split_index = max(1, int(len(shuffled) * (1 - test_ratio))) if len(shuffled) > 1 else 1
    train.extend(shuffled[:split_index])
    test.extend(shuffled[split_index:] or shuffled[:1])

  return train, test


def _top_tokens(records: list[CommentRecord], attribute: str) -> dict[str, list[list[object]]]:
  grouped: dict[str, Counter[str]] = defaultdict(Counter)
  for record in records:
    label = getattr(record, attribute)
    grouped[label].update(tokenize(record.cleaned_text))
  return {
    label: [[token, count] for token, count in counter.most_common(10)]
    for label, counter in sorted(grouped.items())
  }


def analyze_dataset(
  input_path: str | Path,
  output_dir: str | Path,
  *,
  seed: int = 42,
  test_ratio: float = 0.2,
) -> dict[str, object]:
  records = read_comment_csv(input_path)
  for record in records:
    record.cleaned_text = clean_text(record.text)
    record.bootstrap_label = bootstrap_label(record.text)

  train_records, test_records = _stratified_split(records, test_ratio, seed)
  model = MultinomialNaiveBayes(alpha=1.0).fit(
    [tokenize(record.cleaned_text) for record in train_records],
    [record.bootstrap_label for record in train_records],
  )

  test_predictions = model.predict([tokenize(record.cleaned_text) for record in test_records])
  metrics = classification_metrics(
    [record.bootstrap_label for record in test_records],
    test_predictions,
  )

  all_predictions = model.predict([tokenize(record.cleaned_text) for record in records])
  for record, prediction in zip(records, all_predictions):
    record.model_prediction = prediction

  distribution = Counter(record.model_prediction for record in records)
  bootstrap_distribution = Counter(record.bootstrap_label for record in records)
  example_records = {
    label: [record.text for record in records if record.model_prediction == label][:3]
    for label in ("positif", "netral", "negatif")
  }

  output_dir = Path(output_dir)
  output_dir.mkdir(parents=True, exist_ok=True)
  write_predictions_csv(output_dir / "predictions.csv", records)

  report = {
    "dataset": {
      "source_file": str(Path(input_path).name),
      "record_count": len(records),
      "train_count": len(train_records),
      "test_count": len(test_records),
      "seed": seed,
      "notes": [
        "Notebook asli tidak menyertakan corpus berlabel final.",
        "Label bootstrap dibentuk dari leksikon yang diekstrak dari artefak notebook.",
        "Model Naive Bayes di repo ini adalah rekonstruksi reproducible, bukan salinan one-to-one dari eksperimen skripsi.",
      ],
    },
    "bootstrap_distribution": dict(bootstrap_distribution),
    "model_distribution": dict(distribution),
    "evaluation": metrics,
    "examples": example_records,
    "top_tokens_by_prediction": _top_tokens(records, "model_prediction"),
  }

  (output_dir / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
  return report
