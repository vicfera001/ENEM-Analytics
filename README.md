# ENEM Analytics 📊

![Python](https://img.shields.io/badge/Python-3.11-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-green)

A Data Engineering and Analytics project developed using the official ENEM 2025 microdata published by INEP.

The project demonstrates a complete analytical workflow, from raw CSV microdata to a PostgreSQL analytical database, using Python for ETL, SQL for analytical queries, and PostgreSQL as the Data Warehouse.

## Project Goals

- Explore the official ENEM 2025 microdata.
- Build an ETL pipeline in Python.
- Create a relational analytical database.
- Produce educational indicators for schools.
- Compare school performance using SQL.
- Prepare the project for Power BI dashboards.

## Technologies

- Python 3.11
- Pandas
- PostgreSQL 15
- SQL
- Git
- GitHub

Future versions may include:

- Power BI
- Docker
- GitHub Actions

## Repository Structure

```text
ENEM-Analytics/

├── python/
│   ├── explorador_enem.py
│   ├── identificar_escolas.py
│   ├── catalogo_escolas.py
│   ├── estatisticas_escolas.py
│   ├── ranking_escolas_publicas.py
│   └── ...

├── sql/
│   └── ddl/
│       └── schema_enem_analytics.sql

├── data/
│   ├── raw/
│   └── processed/

├── requirements.txt
├── .gitignore
└── README.md
```

The `data/raw`, `data/processed`, and virtual environment folders are not versioned because they contain large files or local environment resources.

## Database Model

Current tables:

- `dim_escolas`
- `fato_resultados_enem`

Current analytical views:

- `vw_estatisticas_escolas`
- `vw_ranking_escolas_publicas`
- `vw_dashboard_escolas`

## ETL Pipeline

```text
Official ENEM CSV files
          │
          ▼
Python ETL
          │
          ▼
Processed CSV files
          │
          ▼
PostgreSQL
          │
          ▼
SQL analytical views
          │
          ▼
Power BI
```

## Current Features

- School catalog and identification.
- School-level descriptive statistics.
- Public-school ranking.
- PostgreSQL analytical database.
- Reusable SQL views.
- Git version control.
- Public GitHub repository.

## Power BI Dashboard Preview

The first Power BI dashboard presents the performance and ranking of public schools in São Caetano do Sul based on the ENEM 2025 microdata.

![Public Schools Dashboard](docs/images/dashboard-public-schools.png)

The dashboard includes:

- Average overall ENEM score
- Average Mathematics score
- Average essay score
- Number of students with complete results
- Public-school ranking
- Interactive school selection

The interactive Power BI version may be published in a future update.

## Data Source

Official ENEM 2025 Microdata, published by the Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira — INEP.

The raw microdata are not stored in this repository.

## Methodological Note

School-level averages are calculated only for records with:

- presence in all four objective examinations;
- valid scores in Natural Sciences, Human Sciences, Languages, and Mathematics;
- an available essay score.

The field currently called `taxa_resultados_completos` represents the proportion of complete results among records linked to a school. It is not yet the official ENEM participation rate based on the total number of graduating students.

## Author

**Victor Ferauche**

Mathematics Teacher  
Educational Researcher  
Data Science Student — FIAP

GitHub: `vicfera001`

## Project Status

🚧 In development

Next milestones:

- Complete the school dimension.
- Create Power BI dashboards.
- Add data-quality checks.
- Organize SQL views into separate files.
- Expand the analysis to additional municipalities and years.
