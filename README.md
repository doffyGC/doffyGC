# 👋 Hi, I'm Guilherme
 
## Who Am I?
 
I'm a Software Engineering student at the Federal University of Pampa (Unipampa), building full-stack web systems and applied AI (RAG pipelines, LLM agents and explainable machine learning). I also do research on cybersecurity for smart grids.
 
## 💻 Tech Stack
 
### 🤖 AI & Data
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=fff)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![SHAP](https://img.shields.io/badge/SHAP-XAI_Library-red?style=for-the-badge&labelColor=green)
![Agno](https://img.shields.io/badge/Agno-LLM_Agents-black?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-orange?style=for-the-badge)
 
### 🎨 Frontend
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Svelte](https://img.shields.io/badge/SvelteKit-FF3E00?style=for-the-badge&logo=svelte&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
 
### ⚙ Backend
![Node.js](https://img.shields.io/badge/Node.js-6DA55F?style=for-the-badge&logo=node.js&logoColor=white)
![Express.js](https://img.shields.io/badge/Express.js-404D59?style=for-the-badge&logo=express&logoColor=61DAFB)
![NestJS](https://img.shields.io/badge/NestJS-E0234E?style=for-the-badge&logo=nestjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
 
### 💾 Databases
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-4EA94B?style=for-the-badge&logo=mongodb&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&logo=firebase&logoColor=black)
 
### 🔧 DevOps & Testing
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Jest](https://img.shields.io/badge/Jest-C21325?style=for-the-badge&logo=jest&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
 
## 🔬 Research Interests
 
- ❓ **Explainable Artificial Intelligence (XAI)**
- 🤖 **Agentic AI**
- 🛡️ **Cybersecurity**
- 🌐 **Internet of Things (IoT)**
## 🏆 Projects
 
### 🤖 AI & Research
 
⭐⭐⭐ **ERENO AI — Adversarial IDS Lab for Smart Grids**
Agentic AI architecture built on top of ERENO, a synthetic IEC 61850/GOOSE traffic generator. A Red Team × Blue Team loop where a Strategist agent proposes parameterized attacks, the IDS is retrained, and an Analyst agent uses XAI to explain which features evaded the detector. [Repository](https://github.com/sequincozes/ereno-ai)
 
⭐⭐⭐ **ERENO & ERENO 2.0 — Smart Grid Traffic Generator**
Implemented benign network degradation mechanisms and new dataset metadata columns in ERENO (Java), and built the first version of the ERENO 2.0 front-end for configuring attacks, IEDs and GOOSE flows, with Firebase persistence and deployment.
 
⭐⭐⭐ **Gray-GOOSE — Explainable ML Evaluation on IEC 61850**
Reproducible pipeline that trains and evaluates machine learning models against grayhole DoS attacks on GOOSE traffic, with SHAP explanations comparing runs with and without delta features. Fully packaged in Docker, so the experiment runs with a single command. [Repository](https://github.com/doffyGC/explicability-GOOSE-research)
 
⭐⭐ **UniBot — Pampa Live Messenger**
Institutional conversational assistant for Unipampa, inspired by Windows Live Messenger, where courses, departments and services become chat contacts. An orchestrator combines quick facts, hybrid-retrieval RAG over ChromaDB, conversation memory and an external search fallback. Python, FastAPI, Agno, React and Vite, with 39 Pytest tests. [Repository](https://github.com/doffyGC/UniBot)
 
⭐⭐⭐ **InsightMiner — AI Data Analysis Agent**
AI agent that turns any dataset (CSV, Excel, Parquet or JSON) into a ranked board of findings you can check: statistical tests and code compute every number, and the LLM only narrates, with each figure it writes checked against the computed facts. Ships a chat CLI with sandboxed pandas/DuckDB queries, self-contained HTML reports and a web dashboard. Python, FastAPI, Agno, DuckDB and React, with a benchmark that finds 34 of 34 planted insights. [Repository](https://github.com/doffyGC/InsightMiner)
 
### 🌐 Full-Stack
 
⭐⭐⭐ **Scavenger Project — School Gymkhana Management System**
Full-stack platform deployed in a real school: teams, challenges, penalties, feedback and notifications, with JWT-protected routes and a transactional email queue (BullMQ + Redis). Migrated to a multi-tenant architecture. React, Node.js/Express and MongoDB Atlas. [Repository](https://github.com/ScavengerProject/ScavengerProject-repo)
 
⭐⭐⭐ **PET-Saúde Tech IV — Health Department Communication System**
Platform for the Health Department of Jaguari (RS) to reach citizens about child and pregnancy vaccination, patient transport and exams. React, NestJS, PostgreSQL, Docker and the GovBR-DS design system. [Repository](https://github.com/PET-Saude-Tech-IV/pet-saude-tech-iv)
 
⭐⭐ **Demeter — Heavy Machinery Rental Marketplace**
Marketplace with a full negotiation workflow modeled with the State pattern, plus Builder and Decorator for ad creation and notifications. Chat, reviews and notifications. Node.js/Express/Firebase backend and SvelteKit frontend. [Repository](https://github.com/demeter-project-unipampa/renter-api)
 
## 📊 GitHub Stats
 
![My Github Stats](https://github-readme-stats.vercel.app/api?username=doffyGC)
![Top Langs](https://github-readme-stats.vercel.app/api/top-langs/?username=doffyGC&layout=compact&langs_count=10&exclude_repo=kasweb)
 
