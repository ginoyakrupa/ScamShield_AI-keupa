"""ScamShield: ML model + lookalike-domain rules for scam URL detection."""
import re
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlparse
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

OFFICIAL = {"amazon.com", "amazon.in", "flipkart.com", "google.com", "google.co.in", "paytm.com",
            "phonepe.com", "sbi.co.in", "onlinesbi.sbi", "hdfcbank.com", "icicibank.com",
            "facebook.com", "instagram.com", "whatsapp.com", "youtube.com", "microsoft.com",
            "apple.com", "netflix.com", "github.com", "linkedin.com", "wikipedia.org"}
BRANDS = {d.split(".")[0] for d in OFFICIAL}
WORDS = ["login", "verify", "secure", "update", "free", "offer", "gift", "winner", "kyc",
         "bonus", "account", "password", "reward", "claim", "lottery"]


def parse(url):
    if "://" not in url:
        url = "http://" + url
    p = urlparse(url.lower().strip())
    return p, (p.hostname or "").removeprefix("www.")


def registered(host):
    parts = host.split(".")
    n = 3 if len(parts) > 2 and parts[-2] in {"co", "com", "org", "net", "ac", "gov"} else 2
    return ".".join(parts[-n:])


def features(url):
    p, host = parse(url)
    full = p.geturl()
    return [len(full), host.count("."), host.count("-"), sum(c.isdigit() for c in host),
            int("@" in p.netloc), int(bool(re.fullmatch(r"[\d.]+", host))),
            int(p.scheme == "https"), sum(w in full for w in WORDS), int("xn--" in host)]


def lookalike(host):
    for token in re.split(r"[.\-]", host):
        fixed = token.replace("rn", "m").replace("vv", "w").translate(str.maketrans("015", "ols"))
        for brand in BRANDS:
            if fixed == brand or (len(brand) >= 5 and ((len(brand) >= 6 and brand in fixed) or
                    SequenceMatcher(None, fixed, brand).ratio() >= 0.85)):
                return brand
    return None


def train():
    df = pd.read_csv(Path(__file__).with_name("dataset.csv"))
    X = [features(u) for u in df.url]
    Xa, Xb, ya, yb = train_test_split(X, df.label, test_size=0.2, random_state=42, stratify=df.label)
    model = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42).fit(Xa, ya)
    return model, model.score(Xb, yb)


MODEL, ACCURACY = train()


def check(url):
    p, host = parse(url)
    domain = registered(host)
    if not host:
        raise ValueError("Invalid URL")
    if domain in OFFICIAL and "@" not in p.netloc:
        danger = 5 if p.scheme == "https" else 30
        reasons = ["Official domain: " + domain]
    else:
        danger = round(MODEL.predict_proba([features(url)])[0][1] * 100)
        reasons = []
        brand = lookalike(host)
        if brand:
            danger = max(danger, 92)
            reasons.append(f"'{brand}' jevu dekhay chhe pan official site nathi (fake hoi shake)")
        f = features(url)
        for hit, text in [(f[5], "Domain ni jagya e IP address"), (f[4], "URL ma @ chhe"),
                          (f[8], "Chhupayela (punycode) akshar"), (f[7], "Login/offer/KYC jeva shabdo"),
                          (not f[6], "HTTPS nathi")]:
            if hit:
                reasons.append(text)
    verdict = "SAFE" if danger < 35 else "SAVDHAN" if danger < 70 else "DANGER"
    brand = None if domain in OFFICIAL else lookalike(host)
    original = sorted((d for d in OFFICIAL if d.split(".")[0] == brand), key=lambda d: (not d.endswith(".com"), d))
    return {"original": original[0] if original else None, "url": url, "host": host, "domain": domain, "danger": danger, "safe": 100 - danger, "verdict": verdict,
            "reasons": reasons or ["Koi khaas jokham na sanket nathi malya (guarantee nathi)"]}
