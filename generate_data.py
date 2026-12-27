"""Generate the sample CRM data (fictional sportswear brand "AtlasFit") into ./data."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)
START, END = date(2025, 1, 1), date(2026, 12, 26)


def write(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def rand_date(a, b):
    return a + timedelta(days=random.randint(0, (b - a).days))


# ---------- Calendar ----------
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
days = [START + timedelta(n) for n in range((date(2026, 12, 31) - START).days + 1)]
write("calendar.csv", ["Date", "Year", "Quarter", "MonthNo", "Month", "YearMonth"],
      [[d, d.year, f"Q{(d.month - 1) // 3 + 1}", d.month, MONTHS[d.month - 1], f"{d:%Y-%m}"] for d in days])

# ---------- Stores ----------
stores = [(1, "Online Shop", "Online", "Web"), (2, "AtlasFit Casablanca", "Store", "Casablanca"),
          (3, "AtlasFit Rabat", "Store", "Rabat"), (4, "AtlasFit Marrakech", "Store", "Marrakech"),
          (5, "AtlasFit Tanger", "Store", "Tanger"), (6, "AtlasFit Agadir", "Store", "Agadir")]
write("stores.csv", ["StoreID", "StoreName", "Channel", "StoreCity"], stores)

# ---------- Products (price in MAD) ----------
catalog = {
    "Running": [("Running Shoes", 790), ("Running T-Shirt", 190), ("Running Shorts", 210), ("Windbreaker", 450)],
    "Football": [("Football Jersey", 320), ("Football Boots", 690), ("Football Socks", 70), ("Training Tracksuit", 540)],
    "Fitness": [("Compression Top", 260), ("Leggings", 290), ("Sports Bra", 230), ("Gym Hoodie", 420)],
    "Outdoor": [("Hiking Jacket", 890), ("Trail Shoes", 850), ("Fleece", 390)],
    "Swimming": [("Swimsuit", 310), ("Swim Shorts", 180), ("Swim Cap", 60)],
}
products = []
for cat, items in catalog.items():
    for name, price in items:
        for line, mult in (("Essential", 1.0), ("Pro", 1.45)):
            p = round(price * mult)
            products.append((len(products) + 1, f"{line} {name}", cat, line, p, round(p * random.uniform(.45, .62), 2)))
write("products.csv", ["ProductID", "ProductName", "Category", "ProductLine", "ListPrice", "UnitCost"], products)

# ---------- Customers ----------
first_f = ["Salma", "Imane", "Yasmine", "Kenza", "Meryem", "Nour", "Sara", "Hajar", "Lina", "Aya"]
first_m = ["Youssef", "Adam", "Mehdi", "Omar", "Anas", "Hamza", "Ilyas", "Rayan", "Karim", "Amine"]
last = ["Alaoui", "Bennani", "Tazi", "Idrissi", "Berrada", "Fassi", "Chraibi", "Lahlou", "Naciri", "Ouazzani",
        "Amrani", "Sefrioui", "Kabbaj", "Belkadi", "Zniber"]
cities = ["Casablanca", "Rabat", "Marrakech", "Tanger", "Agadir", "Fes"]
customers = []
for cid in range(1, 801):
    gender = random.choice(["Female", "Male"])
    fn = random.choice(first_f if gender == "Female" else first_m)
    ln = random.choice(last)
    age = int(random.triangular(16, 60, 27))
    group = "16-24" if age < 25 else "25-34" if age < 35 else "35-44" if age < 45 else "45+"
    signup = rand_date(date(2024, 6, 1), date(2026, 11, 30))
    customers.append((cid, f"{fn} {ln}", f"{fn}.{ln}{cid}@example.com".lower(), gender, age, group,
                      random.choices(cities, [34, 20, 16, 13, 10, 7])[0],
                      random.choice(["Football", "Running", "Fitness", "Outdoor", "Swimming"]),
                      random.choices(["Instagram", "Google", "In store", "Referral", "TikTok"], [28, 18, 30, 12, 12])[0],
                      signup))
write("customers.csv", ["CustomerID", "CustomerName", "Email", "Gender", "Age", "AgeGroup", "City",
                        "FavouriteSport", "AcquisitionSource", "SignupDate"], customers)

# ---------- Campaigns ----------
camp_def = [("Spring Running 2025", "Email", date(2025, 3, 1), 3000, "Running"),
            ("Summer Swim 2025", "Instagram", date(2025, 6, 1), 4200, "Swimming"),
            ("Back to Sport 2025", "SMS", date(2025, 9, 1), 1800, "Fitness"),
            ("Winter Outdoor 2025", "Google Ads", date(2025, 11, 15), 5500, "Outdoor"),
            ("Spring Running 2026", "Email", date(2026, 3, 1), 3400, "Running"),
            ("World Football 2026", "TikTok", date(2026, 6, 1), 8000, "Football"),
            ("Back to Sport 2026", "SMS", date(2026, 9, 1), 2200, "Fitness"),
            ("Winter Outdoor 2026", "Google Ads", date(2026, 11, 15), 6000, "Outdoor")]
campaigns = []
for i, (name, channel, start, budget, cat) in enumerate(camp_def, 1):
    reached = random.randint(4000, 25000)
    responses = int(reached * random.uniform(.04, .14))
    campaigns.append((i, name, channel, cat, start, start + timedelta(40), budget, reached, responses))
write("campaigns.csv", ["CampaignID", "CampaignName", "CampaignChannel", "TargetCategory", "StartDate", "EndDate",
                        "Budget", "Reached", "Responses"], campaigns)

# ---------- Sales ----------
weights = [min(random.paretovariate(1.6), 6) for _ in customers]  # a few very loyal buyers
season = {1: .8, 2: .7, 3: 1.0, 4: 1.0, 5: 1.1, 6: 1.3, 7: 1.1, 8: .9, 9: 1.35, 10: 1.0, 11: 1.2, 12: 1.4}
sales, order_id, line_id = [], 0, 0
day = START
while day <= END:
    growth = 1.0 if day.year == 2025 else 1.18
    pool = [(c, w) for c, w in zip(customers, weights) if c[9] <= day]
    n = int(random.gauss(6.5, 1.8) * season[day.month] * growth)
    for cust, _ in zip(random.choices([p[0] for p in pool], [p[1] for p in pool], k=max(n, 0)), range(max(n, 0))):
        order_id += 1
        near = next((s[0] for s in stores if s[3] == cust[6]), 2)
        store = 1 if random.random() < .38 else near
        camp = next((c for c in campaigns if c[4] <= day <= c[5]), None)
        for _ in range(random.choices([1, 2, 3], [60, 28, 12])[0]):
            line_id += 1
            pool_p = [p for p in products if p[2] == cust[7]] if random.random() < .5 else products
            prod = random.choice(pool_p)
            qty = random.choices([1, 2, 3], [78, 17, 5])[0]
            in_camp = camp is not None and prod[2] == camp[3] and random.random() < .65
            disc = .15 if in_camp else random.choices([0, .1], [85, 15])[0]
            net = round(prod[4] * qty * (1 - disc), 2)
            sales.append((line_id, order_id, day, cust[0], prod[0], store, camp[0] if in_camp else "",
                          qty, prod[4], disc, net, round(prod[5] * qty, 2)))
    day += timedelta(1)
write("sales.csv", ["SaleID", "OrderID", "OrderDate", "CustomerID", "ProductID", "StoreID", "CampaignID",
                    "Quantity", "UnitPrice", "Discount", "NetAmount", "CostAmount"], sales)

# ---------- B2B opportunities (team kits for clubs, gyms, schools) ----------
kinds = ["Football Club", "Gym", "Private School", "Running Club", "Company", "Swimming Club"]
reps = ["Nadia", "Reda", "Samir", "Leila"]
stages = {"1. Lead": 10, "2. Qualified": 25, "3. Proposal": 50, "4. Negotiation": 75, "5. Won": 100, "6. Lost": 0}
opps = []
for i in range(1, 221):
    created = rand_date(START, END - timedelta(5))
    old = (END - created).days > 90
    stage = random.choices(list(stages), [2, 2, 3, 2, 52, 39] if old else [28, 24, 22, 14, 7, 5])[0]
    close = created + timedelta(random.randint(15, 90))
    if stage[0] in "56":
        close = min(close, END)
    else:
        close = max(close, END + timedelta(random.randint(5, 60)))
    opps.append((i, f"{random.choice(cities)} {random.choice(kinds)} {i:03d}", random.choice(reps), stage,
                 random.randrange(8000, 120000, 500), stages[stage] / 100, created, close))
write("opportunities.csv", ["OpportunityID", "AccountName", "SalesRep", "Stage", "DealValue", "Probability",
                            "CreatedDate", "CloseDate"], opps)

# ---------- Customer service tickets ----------
tickets = []
for i, s in enumerate(random.sample(sales, 650), 1):
    opened = min(s[2] + timedelta(random.randint(1, 14)), END)
    kind = random.choices(["Size exchange", "Delivery delay", "Quality issue", "Refund", "Product question"],
                          [38, 22, 15, 10, 15])[0]
    status = "Open" if (END - opened).days < 20 and random.random() < .7 else "Closed"
    res = random.randint(1, 9) if status == "Closed" else ""
    score = max(1, min(5, round(5.2 - res * .35 + random.uniform(-1, .6)))) if res != "" else ""
    tickets.append((i, s[3], opened, kind, status, res, score))
write("tickets.csv", ["TicketID", "CustomerID", "OpenedDate", "TicketType", "Status", "ResolutionDays",
                      "Satisfaction"], tickets)
