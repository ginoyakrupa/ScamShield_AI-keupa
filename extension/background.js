chrome.tabs.onUpdated.addListener(async (tabId, info, tab) => {
  if (info.status !== "complete" || !/^https?:/.test(tab.url || "")) return;
  let r;
  try {
    const res = await fetch("http://127.0.0.1:5000/check", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: tab.url })
    });
    r = await res.json();
    if (!res.ok) return;
  } catch {
    chrome.action.setBadgeText({ tabId, text: "OFF" });
    await chrome.storage.session.remove("tab" + tabId);
    return;
  }
  const color = { SAFE: "#15803d", SAVDHAN: "#b45309", DANGER: "#b91c1c" }[r.verdict];
  chrome.action.setBadgeText({ tabId, text: r.safe + "%" });
  chrome.action.setBadgeBackgroundColor({ tabId, color });
  await chrome.storage.session.set({ ["tab" + tabId]: r });
  if (r.verdict === "SAFE") return;
  chrome.scripting.executeScript({
    target: { tabId },
    args: [r, color],
    func: (r, color) => {
      const b = document.createElement("div");
      b.style.cssText = `position:fixed;top:0;left:0;right:0;z-index:2147483647;padding:16px;
        background:${color};color:#fff;font:bold 16px sans-serif;text-align:center;cursor:pointer`;
      b.textContent = `${r.verdict}! Risk ${r.danger}%. ${r.reasons[0]}. Password/OTP/payment na nakho. (bandh karva click karo)`;
      b.onclick = () => b.remove();
      document.documentElement.appendChild(b);
    }
  }).catch(() => {});
});
