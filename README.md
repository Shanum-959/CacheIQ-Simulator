# CacheIQ — Cache Replacement Policy Simulator

[![Python](https://img.shields.io/badge/Python-3.x-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange)](https://scikit-learn.org/)

A cache replacement policy simulator that compares traditional algorithms (LRU, FIFO, LFU, Clock) against a Machine Learning–based policy, helping visualize and evaluate cache performance under different access patterns.

---

## Overview

Cache replacement policies decide which data to evict when a cache is full. This project implements and compares the most widely used policies alongside a custom ML-powered policy trained to predict optimal replacement decisions based on historical access patterns.

---

## Features

- Implements four classic cache replacement policies: LRU, FIFO, LFU, and Clock
- ML-powered replacement policy trained on cache access data using a Random Forest Classifier
- Synthetic dataset generation for training and testing
- Interactive interface to compare policy performance side-by-side
- Hit/miss ratio evaluation across policies

---

## Tech Stack

`Python` · `Streamlit` · `Scikit-learn` · `Pandas` · `NumPy`

---

## Project Structure

```
CacheIQ-Simulator/
├── app.py               # Application entry point
├── streamlit_app.py      # Streamlit interface
├── ai_policy.py           # ML-based cache replacement policy
├── generate_data.py       # Synthetic dataset generator
├── train_model.py         # Model training script
├── cache_dataset.csv      # Generated training dataset
├── cache_model.pkl        # Trained ML model
├── main.py                # Core simulation logic
└── README.md
```

---

## Run Locally

```bash
# 1 — Clone the repository
git clone https://github.com/Shanum-959/CacheIQ-Simulator.git
cd CacheIQ-Simulator

# 2 — Install dependencies
pip install streamlit scikit-learn pandas numpy

# 3 — (Optional) Regenerate dataset and retrain the model
python generate_data.py
python train_model.py

# 4 — Run the application
streamlit run streamlit_app.py
```

---

## How It Works

1. **Data Generation** — `generate_data.py` creates synthetic cache access patterns to simulate real-world usage.
2. **Model Training** — `train_model.py` trains a Random Forest Classifier on the generated dataset to learn which cache entries are most likely to be reused.
3. **Policy Comparison** — Traditional policies (LRU, FIFO, LFU, Clock) and the ML-based policy (`ai_policy.py`) are run against the same access patterns to compare hit/miss performance.
4. **Visualization** — Results are displayed through an interactive Streamlit interface.

---

## Contact

Developed by **Shanum Shahzad**
Email: shanumshahzad01@gmail.com
[GitHub](https://github.com/Shanum-959) · [LinkedIn](https://www.linkedin.com/in/shanum-shahzad-a6b130296/)
