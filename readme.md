# 🌍 Urban Climate Data Platform

Plateforme **Data Engineering et IA** permettant d’analyser et de prédire les tendances climatiques urbaines à partir de données ouvertes (météo, qualité de l’air et événements urbains).

Ce projet illustre la conception d’une **plateforme data moderne** intégrant ingestion de données, pipelines de transformation, data warehouse, visualisation et modèles de machine learning.

---

# 🎯 Objectifs

L’objectif de ce projet est de construire une **data platform cloud scalable** permettant de :

- collecter des données environnementales via plusieurs APIs
- structurer les données via une **architecture Medallion (Bronze / Silver / Gold)**
- centraliser les données dans un **data warehouse**
- générer des **dashboards analytiques**
- prédire des indicateurs climatiques via **Machine Learning**
- produire des **rapports météo automatiques via LLM**

---

# 🧱 Architecture du système

Le projet suit une architecture inspirée des **data platforms modernes utilisées en entreprise**.




---

# 🗂 Architecture Medallion

## Bronze Layer

Stockage des données **brutes** provenant des APIs.

Exemples :

- `weather_raw`
- `air_quality_raw`
- `events_raw`

---

## Silver Layer

Nettoyage et transformation des données :

- parsing JSON
- normalisation des unités
- gestion des valeurs manquantes

---

## Gold Layer

Tables analytiques utilisées pour :

- dashboards
- prédiction ML
- génération de rapports

---

# 📡 Sources de données

Les données sont collectées depuis plusieurs APIs publiques :

| Source | Description |
|------|------|
| Open Meteo | données météo historiques et prévisions |
| OpenAQ | données globales de qualité de l’air |
| Ticketmaster Discovery API | événements urbains |

Ces sources permettent d’analyser l’interaction entre **météo, pollution et activité urbaine**.

---

# ⚙️ Stack technologique

## Data Engineering

- Python
- Apache Airflow
- Apache Spark
- BigQuery

## Cloud

- Google Cloud Platform
- Google Cloud Storage

## Visualisation

- Looker Studio

## Machine Learning

- Chronos (modèle de forecasting de séries temporelles)
- Hugging Face

## LLM

- génération automatique de rapports météo
- synthèse de données structurées

---

# 🔄 Pipeline de données

Le pipeline suit les étapes suivantes :

1. Ingestion des données depuis les APIs  
2. Stockage des données brutes dans la couche Bronze  
3. Nettoyage et transformation dans la couche Silver  
4. Création de tables analytiques dans la couche Gold  
5. Visualisation via dashboards interactifs  
6. Prédiction d’indicateurs climatiques via modèle ML  
7. Génération automatique de rapports météo via LLM  

---

# 📊 Visualisation

Les dashboards permettent de visualiser :

- évolution de la température
- qualité de l’air
- tendances météo hebdomadaires
- corrélations entre météo et événements

Les dashboards sont réalisés avec **Looker Studio** connecté à **BigQuery**.

---

# 🤖 Machine Learning

Le projet utilise le modèle **Chronos**, un modèle de forecasting de séries temporelles.

Ce modèle permet de prédire :

- température future
- évolution de la qualité de l’air
- tendances climatiques

---

# 🧠 Génération automatique de rapports

Les données analytiques sont envoyées à un **LLM** pour générer automatiquement des résumés.

Exemple de rapport généré :

> This week shows stable weather conditions with moderate temperatures around 22°C. Air quality remained good with occasional peaks due to urban traffic.

