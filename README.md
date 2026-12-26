# RiftIntegrity

RiftIntegrity is a League of Legends data engineering project focused on **data quality, pipeline reliability, and trustworthy player analytics**.

## Objective

Investigate how ingestion and transformation failures can distort League of Legends match statistics, and implement automated checks to detect these issues.

The project aims to answer a central question:

**How can we ensure League of Legends match analytics remain trustworthy when the underlying data pipeline experiences failures?**

## Technology Stack

- **Python** — API integration and data ingestion
- **Riot Games API** — Source of real League of Legends match data
- **PostgreSQL** — Raw data storage and relational database
- **dbt Core** — SQL transformations and data-quality testing
- **Docker Compose** — Reproducible local infrastructure
- **pytest** — Automated Python testing
- **GitHub Actions** — Continuous integration

## Planned Features

- Retrieve real League of Legends match data through Riot's API.
- Preserve raw match data and ingestion metadata.
- Transform raw JSON into analytics-ready relational models.
- Validate data completeness, uniqueness, consistency, and freshness.
- Simulate realistic pipeline failures, including duplicate and missing records.
- Measure how data-quality issues affect player statistics.
- Demonstrate failure detection and recovery.

## Project Status

**Under development.**

RiftIntegrity is being developed as a personal data engineering portfolio project. Implementation details, architecture documentation, and testing results will be added as development progresses.

## Disclaimer

RiftIntegrity is an independent educational project and is not affiliated with or endorsed by Riot Games.
