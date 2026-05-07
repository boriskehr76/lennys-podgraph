# Lenny's Podgraph

An interactive topic explorer for [Lenny's Podcast](https://www.lennysnewsletter.com/podcast) — 264 episodes clustered by theme using machine learning.

**[→ Live app](https://lennys-podgraph.streamlit.app)**

---

## What it does

Lenny's Podcast covers hundreds of conversations across product, growth, leadership and mindset. Finding relevant episodes is hard. This app clusters all episodes by topic so you can explore the archive visually, filter by theme, and jump straight to YouTube.

---

## How it works

### 1. Data
Transcripts sourced from the [ChatPRD open transcript database](https://github.com/ChatPRD/lennys-podcast-transcripts) — 303 raw episode transcripts in markdown format. After cleaning and deduplication: **264 valid episodes**.

### 2. Text cleaning
- Removed timestamps, markdown formatting, speaker labels, URLs
- Stripped guest names appearing inside transcripts
- Applied domain-specific stop words (podcast noise, filler words)

### 3. Feature extraction — SBERT
Each transcript converted to a **384-dimensional semantic vector** using `all-MiniLM-L6-v2` (Sentence-BERT). Unlike TF-IDF, SBERT captures *meaning* — it understands that "growth" and "scaling" are related concepts, producing richer topic groupings.

### 4. Why not TF-IDF?
TF-IDF was the first approach. The elbow method showed no natural clusters — all episodes landed in one giant bucket. The root cause: bag-of-words representations can't distinguish semantically similar but lexically different episodes. Switching to SBERT fixed this.

### 5. Clustering — K-means
K-means run on the full 384-dimensional embeddings (not the 2D projection). K=7 chosen via the elbow method. Final cluster distribution is balanced — no single cluster dominates.

### 6. Visualization — PCA
PCA reduces the 384D vectors to 2D for the episode map. The 2D projection is used for visualization only — clustering runs on the full data.

### 7. Topic labeling
Clusters labeled by extracting top TF-IDF words per cluster after grouping. SBERT does the thinking, TF-IDF does the labeling.

---

## Topics identified

| Topic | Episodes |
|---|---|
| Product-Led Growth | 55 |
| Design & Product Culture | 56 |
| Marketplace & Creator Economy | 54 |
| Personal Growth & Mindset | 44 |
| AI & Engineering | 46 |
| Product Operations | 22 |
| Startups & Founders | 26 |

---

## App features

- **Episode map** — interactive 2D scatter plot, hover for episode details
- **Topic filter** — sidebar with toggle buttons, multi-select
- **Topic distribution** — clickable bar chart that filters all views
- **Episode browser** — sortable table with title, guest, date, duration, YouTube link
- **Show more** — loads all episodes on demand

---

## Tech stack

| Layer | Tools |
|---|---|
| Language | Python |
| NLP | sentence-transformers (`all-MiniLM-L6-v2`) |
| ML | scikit-learn (K-means, PCA, TF-IDF) |
| Data | pandas, numpy |
| Visualization | Plotly |
| App | Streamlit |
| Deployment | Streamlit Community Cloud |

---

## Run locally

```bash
git clone https://github.com/boriskehr76/lennys-podgraph.git
cd lennys-podgraph
pip install -r requirements.txt
streamlit run app.py
```

---

## Project background

Built as a portfolio project to demonstrate end-to-end ML thinking — from raw data to deployed product. The key design decision was diagnosing *why* TF-IDF failed (semantic gap) and switching to a better representation (SBERT), rather than just tuning parameters on a broken approach.

---

*Data from the [ChatPRD open transcript database](https://github.com/ChatPRD/lennys-podcast-transcripts). All episode content belongs to Lenny Rachitsky.*
