from __future__ import annotations

import math
from collections import Counter, defaultdict
from typing import Iterable


class MultinomialNaiveBayes:
  def __init__(self, alpha: float = 1.0) -> None:
    self.alpha = alpha
    self.classes_: list[str] = []
    self.vocabulary_: set[str] = set()
    self.class_token_totals_: dict[str, int] = {}
    self.class_doc_counts_: dict[str, int] = {}
    self.token_counts_: dict[str, Counter[str]] = {}

  def fit(self, documents: Iterable[list[str]], labels: Iterable[str]) -> "MultinomialNaiveBayes":
    grouped_counts: dict[str, Counter[str]] = defaultdict(Counter)
    class_doc_counts: Counter[str] = Counter()
    class_token_totals: Counter[str] = Counter()

    docs = list(documents)
    label_list = list(labels)
    if len(docs) != len(label_list):
      raise ValueError("documents and labels must have the same length")
    if not docs:
      raise ValueError("documents must not be empty")

    for tokens, label in zip(docs, label_list):
      class_doc_counts[label] += 1
      grouped_counts[label].update(tokens)
      class_token_totals[label] += len(tokens)
      self.vocabulary_.update(tokens)

    self.classes_ = sorted(class_doc_counts)
    self.class_doc_counts_ = dict(class_doc_counts)
    self.class_token_totals_ = dict(class_token_totals)
    self.token_counts_ = dict(grouped_counts)
    return self

  def _class_log_probability(self, label: str, tokens: list[str]) -> float:
    total_docs = sum(self.class_doc_counts_.values())
    vocab_size = max(len(self.vocabulary_), 1)
    log_prob = math.log(self.class_doc_counts_[label] / total_docs)
    token_total = self.class_token_totals_[label]
    token_counts = self.token_counts_[label]

    for token in tokens:
      count = token_counts.get(token, 0)
      log_prob += math.log((count + self.alpha) / (token_total + self.alpha * vocab_size))
    return log_prob

  def predict(self, documents: Iterable[list[str]]) -> list[str]:
    predictions: list[str] = []
    for tokens in documents:
      scored = {label: self._class_log_probability(label, tokens) for label in self.classes_}
      predictions.append(max(scored, key=scored.get))
    return predictions


def classification_metrics(labels: list[str], predictions: list[str]) -> dict[str, object]:
  if len(labels) != len(predictions):
    raise ValueError("labels and predictions must have the same length")
  classes = sorted(set(labels) | set(predictions))
  matrix: dict[str, dict[str, int]] = {label: {pred: 0 for pred in classes} for label in classes}
  for actual, predicted in zip(labels, predictions):
    matrix[actual][predicted] += 1

  per_class: dict[str, dict[str, float]] = {}
  total = len(labels)
  correct = 0
  weighted_f1 = 0.0
  macro_f1 = 0.0

  for label in classes:
    tp = matrix[label][label]
    fp = sum(matrix[other][label] for other in classes if other != label)
    fn = sum(matrix[label][other] for other in classes if other != label)
    support = sum(matrix[label].values())
    correct += tp
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    per_class[label] = {
      "precision": round(precision, 4),
      "recall": round(recall, 4),
      "f1": round(f1, 4),
      "support": support,
    }
    macro_f1 += f1
    weighted_f1 += f1 * support

  return {
    "accuracy": round(correct / total if total else 0.0, 4),
    "macro_f1": round(macro_f1 / len(classes) if classes else 0.0, 4),
    "weighted_f1": round(weighted_f1 / total if total else 0.0, 4),
    "per_class": per_class,
    "confusion_matrix": matrix,
  }
