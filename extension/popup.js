const $ = id => document.getElementById(id);
chrome.tabs.query({ active: true, currentWindow: true }, async ([tab]) => {
  if (!/^https?:/.test(tab.url || "")) {
    $("status").textContent = "Aa page check na thai shake. Koi website kholo.";
    return;
  }
  try {
    const res = await fetch("http://127.0.0.1:5000/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: tab.url })
    });
    const r = await res.json();
    if (!res.ok) throw Error(r.error);
    $("status").textContent = r.host;
    $("result").hidden = false;
    $("score").textContent = r.safe + "% safe";
    $("score").style.color = { SAFE: "#4ade80", SAVDHAN: "#fbbf24", DANGER: "#ff6b74" }[r.verdict];
    $("safe").textContent = r.safe + "%";
    $("risk").textContent = r.danger + "%";
    $("verdict").textContent = r.verdict;
    if (r.original) {
      $("fake").hidden = false;
      $("fake").textContent = `Fake hoi shake: ${r.host}. Original site: ${r.original}`;
    }
    $("reasons").replaceChildren(...r.reasons.map(t => Object.assign(document.createElement("li"), { textContent: t })));
  } catch {
    $("status").textContent = "Server band chhe ke URL check na thayu. python app.py chalu karo.";
  }
});
