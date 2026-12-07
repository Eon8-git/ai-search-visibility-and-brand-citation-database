(function () {
  var HF_BASE = "https://huggingface.co/datasets/EON8-Data/ai-search-visibility-brand-citation-database/resolve/main/";
  var data = { engines: [], crawlers: [], studies: [], signals: [] };
  var filtered = { engines: [], crawlers: [], studies: [], signals: [] };
  var activePreset = "allow_search_block_training";

  var LABELS = {
    conversational_ai: "Conversational AI",
    serp_ai_surface: "SERP AI Surface",
    ai_search_engine: "AI Search Engine",
    os_assistant: "OS Assistant",
    search_indexing: "Search Indexing",
    user_triggered_fetcher: "Live User Fetcher",
    model_training: "Model Training",
    training_control_token: "Training Control Token",
    hybrid_search_and_ai: "Hybrid Search + AI",
    allow_for_visibility: "Allow (AI Search Visibility)",
    allow_for_live_fetch: "Allow (Live Retrieval)",
    policy_choice_safe_to_block: "Safe to Block (Training)",
    evaluate_case_by_case: "Evaluate Case-by-Case",
    academic_paper: "Academic Paper",
    industry_benchmark: "Industry Benchmark",
    platform_telemetry: "Platform Telemetry",
    official_specification: "Official Specification",
    vendor_documented: "Vendor Documented",
    empirical_study: "Empirical Study",
    industry_consensus: "Industry Consensus",
    emerging_standard: "Emerging Standard",
    not_supported: "Not supported"
  };

  function el(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (m) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m];
    });
  }
  function safeUrl(u) { return /^https:\/\//.test(u) ? u : "#"; }

  function parseCSV(text) {
    var rows = [], row = [], field = "", i = 0, q = false, ch;
    text = text.replace(/^\uFEFF/, "");
    for (; i < text.length; i++) {
      ch = text[i];
      if (q) {
        if (ch === '"') {
          if (text[i + 1] === '"') { field += '"'; i++; }
          else { q = false; }
        } else { field += ch; }
      } else if (ch === '"') { q = true; }
      else if (ch === ",") { row.push(field); field = ""; }
      else if (ch === "\n" || ch === "\r") {
        if (ch === "\r" && text[i + 1] === "\n") { i++; }
        row.push(field); field = "";
        if (row.length > 1 || row[0] !== "") { rows.push(row); }
        row = [];
      } else { field += ch; }
    }
    if (field !== "" || row.length) { row.push(field); rows.push(row); }
    var head = rows.shift() || [];
    return rows.map(function (r) {
      var o = {};
      head.forEach(function (h, k) { o[h] = r[k] === undefined ? "" : r[k]; });
      return o;
    });
  }

  function toCSV(items) {
    if (!items.length) return "";
    var cols = Object.keys(items[0]);
    function cell(v) {
      var s = String(v == null ? "" : v);
      return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
    }
    return [cols.map(cell).join(",")].concat(items.map(function (it) {
      return cols.map(function (c) { return cell(it[c]); }).join(",");
    })).join("\n");
  }

  function downloadFile(filename, content, mime) {
    var blob = new Blob([content], { type: mime });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  function loadCSV(filename) {
    return fetch(filename)
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
      .catch(function () {
        return fetch(HF_BASE + filename).then(function (r) {
          if (!r.ok) throw new Error(r.status);
          return r.text();
        });
      })
      .then(parseCSV);
  }

  function fillSelect(id, items, key) {
    var vals = Array.from(new Set(items.map(function (r) { return r[key]; }).filter(Boolean))).sort();
    var s = el(id);
    vals.forEach(function (v) {
      var o = document.createElement("option");
      o.value = v;
      o.textContent = LABELS[v] || v;
      s.appendChild(o);
    });
  }

  function impactBadge(v) {
    var cls = v === "high" ? "b-green" : (v === "medium" ? "b-blue" : (v === "not_supported" ? "b-red" : "b-gray"));
    return '<span class="badge ' + cls + '">' + esc(LABELS[v] || v) + "</span>";
  }

  function verBadge(v) {
    return v === "verified" ? '<span class="badge b-green">Verified</span>' : '<span class="badge b-amber">Unverified</span>';
  }

  function drawEngines() {
    var q = el("e-q").value.toLowerCase().trim(), cat = el("e-cat").value, ads = el("e-ads").value, ver = el("e-ver").value;
    filtered.engines = data.engines.filter(function (r) {
      if (cat && r.engine_category !== cat) return false;
      if (ads && r.ads_or_sponsored_units !== ads) return false;
      if (ver && r.verification_status !== ver) return false;
      if (q) {
        var hay = [r.engine_name, r.vendor, r.search_bot_token, r.user_fetcher_token, r.training_opt_out_token, r.utm_or_referer_tracking, r.local_business_feed, r.notes].join(" ").toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });
    el("e-rows").innerHTML = filtered.engines.map(function (r) {
      return "<tr>" +
        '<td><div class="j-name">' + esc(r.engine_name) + '</div><div class="small">' + esc(r.vendor) + " · " + esc(LABELS[r.engine_category] || r.engine_category) + "</div></td>" +
        '<td><div class="small"><strong>Search:</strong> <code>' + esc(r.search_bot_token) + '</code><br><strong>Fetch:</strong> <code>' + esc(r.user_fetcher_token) + '</code><br><strong>Train opt-out:</strong> <code>' + esc(r.training_opt_out_token) + "</code></div></td>" +
        '<td><div class="small">' + esc(r.utm_or_referer_tracking) + "<br><strong>Ads/Sponsored:</strong> " + esc(r.ads_or_sponsored_units) + "</div></td>" +
        '<td><div class="small"><strong>Local:</strong> ' + esc(r.local_business_feed) + "<br><strong>Commerce:</strong> " + esc(r.ecommerce_product_feed) + "</div>" +
          '<details><summary>Index &amp; notes</summary><p>Index: ' + esc(r.search_index_basis) + "</p><p>" + esc(r.notes) + "</p>" +
          '<p class="small">Source: <a href="' + esc(safeUrl(r.primary_source_url)) + '" target="_blank" rel="noopener">' + esc(r.primary_source_name) + "</a></p></details></td>" +
        '<td class="c">' + esc(r.llms_txt_official_support) + "</td>" +
        '<td class="c">' + verBadge(r.verification_status) + "</td></tr>";
    }).join("") || '<tr><td colspan="6" style="text-align:center;padding:20px">No engines match.</td></tr>';
    el("e-count").textContent = "Showing " + filtered.engines.length + " of " + data.engines.length + " AI search engines";
  }

  function drawCrawlers() {
    var q = el("b-q").value.toLowerCase().trim(), role = el("b-role").value, cite = el("b-cite").value, act = el("b-act").value;
    filtered.crawlers = data.crawlers.filter(function (r) {
      if (role && r.crawler_role !== role) return false;
      if (cite && r.blocks_ai_citations_if_disallowed !== cite) return false;
      if (act && r.recommended_geo_action !== act) return false;
      if (q) {
        var hay = [r.user_agent_token, r.vendor, r.crawler_role, r.summary, r.notes].join(" ").toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });
    el("b-rows").innerHTML = filtered.crawlers.map(function (r) {
      var citeCls = r.blocks_ai_citations_if_disallowed === "Y" ? "b-red" : (r.blocks_ai_citations_if_disallowed === "partial" ? "b-amber" : "b-green");
      var actCls = r.recommended_geo_action === "policy_choice_safe_to_block" ? "b-amber" : (r.recommended_geo_action === "evaluate_case_by_case" ? "b-blue" : "b-green");
      return "<tr>" +
        '<td><div class="j-name"><code>' + esc(r.user_agent_token) + '</code></div><div class="small">' + esc(r.vendor) + " · " + esc(r.crawler_id) + "</div></td>" +
        '<td><span class="badge b-blue">' + esc(LABELS[r.crawler_role] || r.crawler_role) + "</span></td>" +
        '<td class="c"><span class="badge ' + citeCls + '">' + esc(r.blocks_ai_citations_if_disallowed) + "</span></td>" +
        '<td class="c">' + esc(r.controls_model_training) + "</td>" +
        '<td class="c">' + esc(r.executes_javascript) + "</td>" +
        '<td><span class="badge ' + actCls + '">' + esc(LABELS[r.recommended_geo_action] || r.recommended_geo_action) + "</span>" +
          '<div class="small" style="margin-top:4px">' + esc(r.summary) + "</div>" +
          '<details><summary>IP JSON, notes &amp; source</summary>' +
          (r.published_ip_json_url ? '<p>IP JSON: <a href="' + esc(safeUrl(r.published_ip_json_url)) + '" target="_blank" rel="noopener">' + esc(r.published_ip_json_url) + "</a></p>" : "") +
          "<p>" + esc(r.notes) + "</p>" +
          '<p class="small">Source: <a href="' + esc(safeUrl(r.source_url)) + '" target="_blank" rel="noopener">' + esc(r.source_name) + "</a> · " + esc(r.verification_status) + "</p></details></td></tr>";
    }).join("") || '<tr><td colspan="6" style="text-align:center;padding:20px">No crawlers match.</td></tr>';
    el("b-count").textContent = "Showing " + filtered.crawlers.length + " of " + data.crawlers.length + " AI crawlers & control tokens";
  }

  function drawStudies() {
    var q = el("s-q").value.toLowerCase().trim(), tp = el("s-type").value, dir = el("s-dir").value, ver = el("s-ver").value;
    filtered.studies = data.studies.filter(function (r) {
      if (tp && r.study_type !== tp) return false;
      if (dir && r.citation_impact_direction !== dir) return false;
      if (ver && r.verification_status !== ver) return false;
      if (q) {
        var hay = [r.study_title, r.publisher, r.engines_covered, r.primary_metric, r.key_finding, r.actionable_takeaway].join(" ").toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });
    el("s-rows").innerHTML = filtered.studies.map(function (r) {
      var dCls = r.citation_impact_direction === "positive" ? "b-green" : (r.citation_impact_direction === "negative" ? "b-red" : "b-amber");
      return "<tr>" +
        '<td><a href="' + esc(safeUrl(r.source_url)) + '" target="_blank" rel="noopener"><strong>' + esc(r.study_title) + '</strong></a><div class="small">' + esc(r.publisher) + " (" + esc(r.publication_year) + ") · " + esc(r.study_id) + "</div></td>" +
        '<td><span class="badge b-blue">' + esc(LABELS[r.study_type] || r.study_type) + '</span><div class="small">' + esc(r.engines_covered) + "</div></td>" +
        '<td><div>' + esc(r.key_finding) + '</div><details><summary>Methodology &amp; takeaway</summary><p><strong>Takeaway:</strong> ' + esc(r.actionable_takeaway) + "</p><p><strong>Method:</strong> " + esc(r.methodology_note) + " (" + esc(r.sample_scope) + ")</p><p class=\"small\">" + esc(r.notes) + "</p></details></td>" +
        '<td class="c"><span class="badge ' + dCls + '">' + esc(r.citation_impact_direction) + "</span></td>" +
        '<td class="c">' + verBadge(r.verification_status) + "</td></tr>";
    }).join("") || '<tr><td colspan="5" style="text-align:center;padding:20px">No studies match.</td></tr>';
    el("s-count").textContent = "Showing " + filtered.studies.length + " of " + data.studies.length + " empirical studies & specifications";
  }

  function drawSignals() {
    var q = el("g-q").value.toLowerCase().trim(), pil = el("g-pillar").value, ev = el("g-ev").value, eff = el("g-eff").value;
    filtered.signals = data.signals.filter(function (r) {
      if (pil && r.pillar !== pil) return false;
      if (ev && r.evidence_basis !== ev) return false;
      if (eff && r.implementation_effort !== eff) return false;
      if (q) {
        var hay = [r.signal_name, r.pillar, r.explanation, r.source_name].join(" ").toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      return true;
    });
    el("g-rows").innerHTML = filtered.signals.map(function (r) {
      return "<tr>" +
        '<td><div class="j-name">' + esc(r.signal_name) + '</div><div class="small">' + esc(r.pillar) + " · " + esc(r.signal_id) + "</div>" +
          '<details><summary>Why it matters &amp; source</summary><p>' + esc(r.explanation) + '</p><p class="small">Source: <a href="' + esc(safeUrl(r.source_url)) + '" target="_blank" rel="noopener">' + esc(r.source_name) + "</a> (" + esc(r.verification_status) + ")</p></details></td>" +
        '<td class="c">' + impactBadge(r.chatgpt_impact) + "</td>" +
        '<td class="c">' + impactBadge(r.google_aio_impact) + "</td>" +
        '<td class="c">' + impactBadge(r.perplexity_impact) + "</td>" +
        '<td class="c">' + impactBadge(r.claude_impact) + "</td>" +
        '<td><span class="badge b-blue">' + esc(LABELS[r.evidence_basis] || r.evidence_basis) + '</span><div class="small">Effort: ' + esc(r.implementation_effort) + "</div></td></tr>";
    }).join("") || '<tr><td colspan="6" style="text-align:center;padding:20px">No signals match.</td></tr>';
    el("g-count").textContent = "Showing " + filtered.signals.length + " of " + data.signals.length + " AEO/GEO signals";
  }

  function renderRobots(preset) {
    activePreset = preset;
    var lines = [
      "# Generated by EON8 AI Search Visibility & Brand Citation Database (v1.0, CC BY 4.0)",
      "# Source: https://www.eon8.com/ai-search-visibility-brand-citation-database/",
      "# Preset: " + preset,
      ""
    ];
    var allowBots = [];
    var disallowBots = [];

    data.crawlers.forEach(function (c) {
      if (preset === "allow_all") {
        allowBots.push(c);
      } else if (preset === "strict_search_only") {
        if (c.recommended_geo_action === "policy_choice_safe_to_block" || c.recommended_geo_action === "evaluate_case_by_case") {
          disallowBots.push(c);
        } else {
          allowBots.push(c);
        }
      } else {
        // allow_search_block_training
        if (c.recommended_geo_action === "policy_choice_safe_to_block") {
          disallowBots.push(c);
        } else {
          allowBots.push(c);
        }
      }
    });

    lines.push("# --- ALLOWED: AI Search Indexing & Live Retrieval Bots (Preserve Brand Citations) ---");
    allowBots.forEach(function (c) {
      lines.push("User-agent: " + c.user_agent_token);
      lines.push("Allow: /");
      lines.push("");
    });

    if (disallowBots.length) {
      lines.push("# --- DISALLOWED: Foundation Model Training / Opt-Out Tokens ---");
      disallowBots.forEach(function (c) {
        lines.push("User-agent: " + c.user_agent_token);
        lines.push("Disallow: /");
        lines.push("");
      });
    }

    lines.push("# --- Default rule for general crawlers ---");
    lines.push("User-agent: *");
    lines.push("Allow: /");
    el("robots-output").textContent = lines.join("\n");
  }

  document.querySelectorAll(".tab").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var v = this.getAttribute("data-view");
      document.querySelectorAll(".tab").forEach(function (b) {
        var on = b.getAttribute("data-view") === v;
        b.classList.toggle("active", on);
        b.setAttribute("aria-selected", String(on));
      });
      ["engines", "crawlers", "studies", "signals", "robots"].forEach(function (p) {
        el("panel-" + p).classList.toggle("hidden", p !== v);
      });
    });
  });

  document.querySelectorAll(".btn-preset").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".btn-preset").forEach(function (b) { b.classList.remove("active"); });
      this.classList.add("active");
      renderRobots(this.getAttribute("data-preset"));
    });
  });

  el("e-export").addEventListener("click", function () { downloadFile("ai-search-engines-filtered.csv", toCSV(filtered.engines), "text/csv;charset=utf-8;"); });
  el("b-export").addEventListener("click", function () { downloadFile("ai-crawlers-filtered.csv", toCSV(filtered.crawlers), "text/csv;charset=utf-8;"); });
  el("s-export").addEventListener("click", function () { downloadFile("ai-citation-studies-filtered.csv", toCSV(filtered.studies), "text/csv;charset=utf-8;"); });
  el("g-export").addEventListener("click", function () { downloadFile("ai-geo-signals-filtered.csv", toCSV(filtered.signals), "text/csv;charset=utf-8;"); });

  el("robots-copy").addEventListener("click", function () {
    navigator.clipboard.writeText(el("robots-output").textContent).then(function () {
      el("robots-status").textContent = "Copied robots.txt to clipboard!";
    });
  });
  el("robots-download").addEventListener("click", function () {
    downloadFile("robots.txt", el("robots-output").textContent, "text/plain;charset=utf-8;");
  });

  Promise.all([loadCSV("engines.csv"), loadCSV("crawlers.csv"), loadCSV("studies.csv"), loadCSV("signals.csv")]).then(function (res) {
    data.engines = res[0];
    data.crawlers = res[1];
    data.studies = res[2];
    data.signals = res[3];

    var total = data.engines.length + data.crawlers.length + data.studies.length + data.signals.length;
    var ver = [].concat(data.engines, data.crawlers, data.studies, data.signals).filter(function (r) { return r.verification_status === "verified"; }).length;
    el("st-eng").textContent = data.engines.length;
    el("st-bot").textContent = data.crawlers.length;
    el("st-std").textContent = data.studies.length;
    el("st-sig").textContent = data.signals.length;
    el("st-ver").textContent = ver + "/" + total;

    fillSelect("e-cat", data.engines, "engine_category");
    fillSelect("e-ads", data.engines, "ads_or_sponsored_units");
    fillSelect("b-role", data.crawlers, "crawler_role");
    fillSelect("b-cite", data.crawlers, "blocks_ai_citations_if_disallowed");
    fillSelect("b-act", data.crawlers, "recommended_geo_action");
    fillSelect("s-type", data.studies, "study_type");
    fillSelect("s-dir", data.studies, "citation_impact_direction");
    fillSelect("g-pillar", data.signals, "pillar");
    fillSelect("g-ev", data.signals, "evidence_basis");
    fillSelect("g-eff", data.signals, "implementation_effort");

    ["e-q", "e-cat", "e-ads", "e-ver"].forEach(function (id) { el(id).addEventListener(id.endsWith("-q") ? "input" : "change", drawEngines); });
    ["b-q", "b-role", "b-cite", "b-act"].forEach(function (id) { el(id).addEventListener(id.endsWith("-q") ? "input" : "change", drawCrawlers); });
    ["s-q", "s-type", "s-dir", "s-ver"].forEach(function (id) { el(id).addEventListener(id.endsWith("-q") ? "input" : "change", drawStudies); });
    ["g-q", "g-pillar", "g-ev", "g-eff"].forEach(function (id) { el(id).addEventListener(id.endsWith("-q") ? "input" : "change", drawSignals); });

    drawEngines();
    drawCrawlers();
    drawStudies();
    drawSignals();
    renderRobots(activePreset);
  }).catch(function () {
    el("e-count").textContent = "Could not load CSV files. Download them from GitHub or Hugging Face linked below.";
  });
})();
