const report = window.TEMPO_SENTIMENT_REPORT ?? {
  dataset: { record_count: 0, train_count: 0, test_count: 0 },
  evaluation: { accuracy: 0, weighted_f1: 0 },
  model_distribution: {},
  bootstrap_distribution: {},
  top_tokens_by_prediction: {},
  examples: {},
};

function formatPercent(value) {
  return `${(Number(value) * 100).toFixed(1)}%`;
}

function fillMetrics() {
  const metrics = {
    "record-count": report.dataset.record_count,
    "train-count": report.dataset.train_count,
    "test-count": report.dataset.test_count,
    "accuracy-score": formatPercent(report.evaluation.accuracy),
    "weighted-f1": formatPercent(report.evaluation.weighted_f1),
  };

  Object.entries(metrics).forEach(([id, value]) => {
    const node = document.getElementById(id);
    if (node) node.textContent = value;
  });
}

function fillExamples() {
  ["positif", "netral", "negatif"].forEach((label) => {
    const host = document.getElementById(`examples-${label}`);
    if (!host) return;
    host.innerHTML = "";
    (report.examples[label] ?? []).forEach((entry) => {
      const item = document.createElement("li");
      item.textContent = entry;
      host.appendChild(item);
    });
  });
}

function fillTokens() {
  ["positif", "netral", "negatif"].forEach((label) => {
    const host = document.getElementById(`tokens-${label}`);
    if (!host) return;
    host.innerHTML = "";
    (report.top_tokens_by_prediction[label] ?? []).forEach(([token, count]) => {
      const row = document.createElement("tr");
      row.innerHTML = `<td>${token}</td><td>${count}</td>`;
      host.appendChild(row);
    });
  });
}

function setupReveal() {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) entry.target.classList.add("is-visible");
    });
  }, { threshold: 0.12 });

  document.querySelectorAll(".reveal").forEach((node) => observer.observe(node));
}

fillMetrics();
fillExamples();
fillTokens();
setupReveal();
