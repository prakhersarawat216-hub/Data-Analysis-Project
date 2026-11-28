# Phase 1 - Project Definition

## Project
**Official title:** Movie Ratings and Box-Office Analysis  
**Project number:** 22  
**Domain:** Sports and Entertainment  
**Developer:** Prakher Sarawat

## Problem Statement
Movie producers and analysts need dependable ways to understand how ratings, budgets, genres, directors, release years, and distribution markets relate to commercial performance. This project will combine movie data from documented public sources and clearly identified synthetic records to answer practical entertainment-industry questions. The result will be a reproducible analytical system that explains both audience response and box-office performance consistently across Python, SQL, Excel, and dashboard tools.

## Measurable Objectives
1. Build a reproducible dataset pipeline that can process at least 10,000 synthetic movie records and clean at least 95% of records that satisfy the documented validation rules.
2. Calculate and reconcile movie-level profit and ROI for valid budgets, with zero or missing budgets excluded from ROI calculations.
3. Produce at least 10 tested SQL queries and 4 meaningful Python visualizations covering ratings, genres, years, directors, companies, and revenue.
4. Demonstrate consistent KPI totals across Python, SQL, Excel, Streamlit, and supporting Power BI files, subject to the actual availability of desktop tools.

## Business Questions
1. Which movie genres generate the highest worldwide box-office revenue?
2. Which movies achieve the highest audience ratings when a minimum vote threshold is applied?
3. Is there a measurable relationship between movie budgets and worldwide revenue?
4. Which release years had the highest box-office collections?
5. Which directors and production companies have the strongest box-office performance?
6. Do highly rated movies necessarily generate higher revenue?
7. Which movies provide the highest return on investment?

## Target Users
- **Primary users:** B.Tech students, faculty evaluators, and technical viva examiners.
- **Analytical users:** Data analysts, movie-production analysts, and portfolio reviewers.
- **Business users:** Producers, distributors, and marketing teams who need a simple view of revenue and audience performance.

## Business Value
The project provides a repeatable way to compare movie commercial performance, audience ratings, genres, directors, production companies, and market contributions. It can support portfolio decisions, trend discussions, campaign planning, and academic demonstration, but it does not replace a complete professional market study.

## Possible Data-Quality Problems
- Missing budgets, ratings, domestic revenue, international revenue, or release dates.
- Duplicate movie records and inconsistent identifiers.
- Negative, zero, or implausible financial values.
- Invalid ratings outside the 0–10 range.
- Unrealistic runtimes or incorrect release years.
- Inconsistent genre, country, language, and certification names.
- Worldwide revenue that does not reconcile with domestic plus international revenue.
- Mixed currencies or missing currency context.
- Synthetic records accidentally presented as real industry statistics.
- Missing vote counts or ratings based on very small audiences.

## Proposed Scope for This Phase
At this stage, the project will remain a definition and planning deliverable. No data generation or implementation is included until approval to begin Phase 2.

## Working Assumptions
- Synthetic data will be clearly labelled and used for development and testing.
- Public datasets will be evaluated for licence and field suitability before use.
- Financial comparisons will use a consistent base currency and will exclude marketing, distribution, and other costs unless explicitly modelled.
- Missing and invalid financial values will not be replaced with arbitrary numbers.
