"""Creates a SYNTHETIC demo dataset (label 1 = scam, 0 = safe)."""
import csv, random
random.seed(1)
names = ["school", "news", "shop", "travel", "books", "sports", "music", "tech", "food", "health",
         "design", "cloud", "study", "farm", "city", "photo"]
bad = ["login", "verify", "free", "gift", "kyc", "reward", "claim", "secure", "update", "offer"]
rows = set()
while len(rows) < 1000:
    a, b = random.sample(names, 2)
    sub = random.choice(["", "www.", "blog."])
    path = random.choice(["", "/about", "/products/12", "/login", "/contact-us"])
    sch = "https" if random.random() < .92 else "http"
    rows.add((f"{sch}://{sub}{a}{random.choice(['', b, '-' + b])}.{random.choice(['com', 'in', 'org'])}{path}", 0))
while len(rows) < 2000:
    a, b = random.sample(bad, 2)
    n = random.choice(names)
    host = random.choice([f"{a}-{n}-{b}.xyz", f"{n}{random.randint(10,999)}.{a}.top",
                          f"{a}.{b}.{n}-{random.randint(1,99)}.click",
                          ".".join(str(random.randint(2,250)) for _ in range(4))])
    sch = "https" if random.random() < .4 else "http"
    rows.add((f"{sch}://{host}/{random.choice(['', a, b + '?id=' + str(random.randint(1,9999))])}", 1))
with open("dataset.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["url", "label"]); w.writerows(sorted(rows))
