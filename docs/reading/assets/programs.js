// Enhance static worked examples. No file, database, or network access.
(() => {
  const experiments = {
    mount: {
      fields: [["Working directory", "/app", "/tmp"], ["Data mounted", "No", "Yes"]],
      calculate(cwd, mounted) {
        const target = cwd + "/data/shape.json";
        const visible = mounted === "Yes" && target === "/app/data/shape.json";
        return target + (visible ? " exists" : " is missing");
      }
    },
    axis: {
      fields: [["Subtract the mean of", "Each column", "Each row"]],
      calculate(group) {
        const x = [[1, 10, 100], [3, 30, 300]];
        const rows = group === "Each row";
        const groups = rows ? x : x[0].map((_, j) => x.map(row => row[j]));
        const means = groups.map(g => g.reduce((a,b) => a+b, 0) / g.length);
        const result = x.map((row,i) => row.map((v,j) => v - means[rows ? i : j]));
        return "Means  " + means.join(", ") + "\n" + result.map(
          (row,i) => "Frame " + (101+i) + "  [ " + row.join(", ") + " ]"
        ).join("\n");
      }
    },
    score: {
      fields: [["Score", "0.40", "0.29", "0.30", "0.49", "0.50", "0.85"],
               ["Export minimum", "0.50", "0.30"]],
      calculate(score, threshold) {
        const keep = cutoff => Number(score) >= cutoff ? "keep" : "drop";
        return "Preview ≥ 0.30 → " + keep(0.3) + "\nExport ≥ " + threshold + " → " + keep(Number(threshold));
      }
    },
    cache: {
      fields: [["Cache capacity", "2", "1"], ["Requests", "ABA", "AAA", "ABBA", "ABCA"]],
      calculate(capacity, requests) {
        const cache = new Set();
        let misses = 0;
        const trace = Array.from(requests, key => {
          const hit = cache.delete(key);
          if (!hit) misses++;
          cache.add(key);
          if (cache.size > Number(capacity)) cache.delete(cache.values().next().value);
          return key + (hit ? " hit" : " miss") + " → [" + [...cache].join(", ") + "]";
        });
        return "Cache contents, oldest first\n" + trace.join("\n") +
          "\nOutside timer counts " + requests.length + " calls. Inside counts " + misses + ".";
      }
    },
    retry: {
      fields: [["Order", "Commit then ACK", "ACK then commit"],
               ["Crash", "Between steps", "Before both", "After both"]],
      calculate(order, crash) {
        const steps = order.startsWith("Commit") ? ["save", "ack"] : ["ack", "save"];
        const done = steps.slice(0, crash === "Before both" ? 0 : crash === "Between steps" ? 1 : 2);
        const stored = done.includes("save"), ack = done.includes("ack");
        return (stored ? "J saved. " : "No row. ") +
          (ack ? (stored ? "Finished." : "Lost job. No redelivery.") :
            (stored ? "Replay must reuse J." : "Redelivery can finish the job."));
      }
    },
    lifetime: {
      fields: [["Ownership", "Caller", "Queued task"], ["Read", "After return", "Before return"]],
      calculate(owner, read) {
        const live = owner === "Queued task" || read === "Before return";
        return live ? "Storage still owned. First pixel is 17." :
          "Caller destroyed its vector. A read now has undefined behavior.";
      }
    }
  };
  for (const panel of document.querySelectorAll("[data-trace]")) {
    const {fields, calculate} = experiments[panel.dataset.trace];
    const result = document.createElement("output");
    const controls = fields.map(([name, ...values]) => {
      const label = document.createElement("label");
      const select = document.createElement("select");
      for (const value of values) select.add(new Option(value, value));
      label.append(name, document.createElement("br"), select);
      panel.append(label);
      return select;
    });
    const render = () => { result.textContent = calculate(...controls.map(c => c.value)); };
    const reset = document.createElement("button");
    reset.type = "button";
    reset.textContent = "Reset";
    reset.addEventListener("click", () => {
      for (const select of controls) select.selectedIndex = 0;
      render();
    });
    panel.append(result, reset);
    panel.addEventListener("change", render);
    render();
  }
})();
