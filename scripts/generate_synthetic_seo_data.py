# Genera datasets sintéticos para un dashboard SEO/Marketing
# Requiere: pandas, numpy

import os
import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# Crear carpetas
os.makedirs("data", exist_ok=True)

# --- Parámetros ---
days = 90
queries_count = 150
pages_count = 50
sample_per_day = 45
countries = ["AR","MX","CL","ES","US","CO","PE"]
devices = ["mobile","desktop","tablet"]
today = pd.to_datetime("2025-09-12")
dates = pd.date_range(end=today, periods=days).to_pydatetime().tolist()

# --- Generar queries ---
intents = ["comprar","mejor","precio","reseña","cómo","tutorial","servicio","contratar","oferta","descargar"]
topics = ["zapatillas running","hosting web","agencia seo","curso python","tableau tutorial",
          "marketing digital","hotel buenos aires","restaurante vegetariano","smartphones baratos",
          "escuela de inglés","planificador de viajes","impuestos monotributo","libros eróticos",
          "patreon apoyo","wattpad historias"]
modifiers = ["2025","barato","cerca de mi","online","opiniones","comparativa","mejor precio",
             "envío gratis","oferta limitada","guía"]

queries = []
while len(queries) < queries_count:
    q = f"{random.choice(intents)} {random.choice(topics)} {random.choice(modifiers)}"
    q = " ".join(q.split())
    if q not in queries:
        queries.append(q)

# --- Generar páginas ---
pages = [f"https://www.ejemplo.com/{random.choice(['blog','producto','categoria'])}/{i}-{random.choice(['seo','zapas','curso','guia'])}"
         for i in range(pages_count)]

popularity = np.random.exponential(scale=1.0, size=queries_count)
popularity = popularity / popularity.sum()

# --- Funciones helper ---
def sample_position():
    return int(np.clip(np.random.poisson(lam=3) + np.random.randint(0,6), 1, 30))

def expected_ctr_by_position(pos):
    base = 0.35 / (pos**0.7)
    noise = np.random.normal(scale=0.02)
    return max(0.0005, min(0.95, base + noise))

records = []
for d in dates:
    chosen_idx = np.random.choice(np.arange(queries_count), size=sample_per_day, replace=False, p=popularity)
    for idx in chosen_idx:
        query = queries[idx]
        page = random.choice(pages)
        country = random.choice(countries)
        device = np.random.choice(devices, p=[0.7,0.25,0.05])
        channel = np.random.choice(["Organic","Paid","Referral","Social","Email"], p=[0.8,0.08,0.06,0.04,0.02])
        pop_scale = max(0.2, popularity[idx]*2000)
        impressions = int(np.random.poisson(lam=pop_scale) + 1)
        position = sample_position()
        ctr_exp = expected_ctr_by_position(position)
        if device=="mobile":
            ctr_exp *= 0.9
        clicks = int(np.random.binomial(impressions, min(0.98, max(0.0005, ctr_exp))))
        ctr = clicks / impressions if impressions>0 else 0.0
        avg_cpc = np.nan
        cost = 0.0
        if channel == "Paid":
            avg_cpc = round(float(np.random.uniform(0.05, 3.50)), 3)
            cost = round(clicks * avg_cpc, 2)
        conv_rate = 0.02 if channel=="Organic" else 0.04 if channel=="Paid" else 0.01
        conversions = int(np.random.binomial(max(0, clicks), conv_rate))
        revenue = round(conversions * np.random.uniform(5,150),2)
        records.append({
            "date": d.strftime("%Y-%m-%d"),
            "query": query,
            "page": page,
            "country": country,
            "device": device,
            "channel": channel,
            "impressions": impressions,
            "clicks": clicks,
            "ctr": round(ctr,4),
            "position": round(float(position),2),
            "avg_cpc": avg_cpc,
            "cost": round(cost,2),
            "conversions": conversions,
            "revenue": revenue
        })

df_sc = pd.DataFrame.from_records(records)
df_sc.to_csv("../data/search_console_synth.csv", index=False)
print("search_console_synth.csv generado!")

# --- Generar Ads dataset ---
campaigns = [f"Campana_{c}" for c in ["Brand","Generic","Remarketing","Promo"]]
ad_groups = [f"AdGroup_{i}" for i in range(1,16)]
keywords_ads = [f"{random.choice(['comprar','mejor','oferta','resena'])} {random.choice(['hosting','zapatillas','curso','smartphone','seo','tableau'])} {random.choice(['2025','online','barato'])}" for _ in range(40)]

records_ads = []
for d in dates:
    for kw in np.random.choice(keywords_ads, size=12, replace=False):
        campaign = random.choice(campaigns)
        ad_group = random.choice(ad_groups)
        device = np.random.choice(devices, p=[0.6,0.35,0.05])
        country = random.choice(countries)
        impressions = int(np.random.poisson(lam=30) + 1)
        position = sample_position()
        ctr_exp = expected_ctr_by_position(position) * (0.8 if device=="mobile" else 1.0)
        clicks = int(np.random.binomial(impressions, min(0.95, max(0.001, ctr_exp * np.random.uniform(0.6,1.1)))))
        avg_cpc = round(float(np.random.uniform(0.05,4.00)),3)
        cost = round(clicks * avg_cpc,2)
        conversions = int(np.random.binomial(max(0, clicks), p=0.05))
        records_ads.append({
            "date": d.strftime("%Y-%m-%d"),
            "campaign": campaign,
            "ad_group": ad_group,
            "keyword": kw,
            "device": device,
            "country": country,
            "impressions": impressions,
            "clicks": clicks,
            "ctr": round(clicks/impressions if impressions>0 else 0.0,4),
            "avg_cpc": avg_cpc,
            "cost": cost,
            "conversions": conversions
        })

df_ads = pd.DataFrame.from_records(records_ads)
df_ads.to_csv("../data/ads_synth.csv", index=False)
print("ads_synth.csv generado!")