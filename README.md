# 🛡️ Threat Intel Dashboard

A real-time cyber threat monitoring dashboard that simulates attack detection, processes logs, and visualizes security insights through an interactive web interface.

---

## 📌 Overview

This project demonstrates a simplified **Threat Intelligence System** inspired by real-world SIEM (Security Information and Event Management) tools.

It simulates how security systems:
- Collect logs
- Detect threats
- Store alerts
- Visualize attack patterns

The goal is to showcase **end-to-end system design** involving backend, database, and frontend integration.

---

## ⚙️ Features

- 🔄 Real-time alert updates (auto-refresh every few seconds)
- 📊 Dynamic attack analytics (chart visualization)
- 🚨 Threat classification (Attack, DDoS, Login Attempt, etc.)
- 🎨 Clean dashboard UI with modern design
- 🧠 Rule-based threat detection system
- 🔁 Live data simulation using collector

---

## 🏗️ Project Architecture
# 🛡️ Threat Intel Dashboard

A real-time cyber threat monitoring dashboard that simulates attack detection, processes logs, and visualizes security insights through an interactive web interface.

---

## 📌 Overview

This project demonstrates a simplified **Threat Intelligence System** inspired by real-world SIEM (Security Information and Event Management) tools.

It simulates how security systems:
- Collect logs
- Detect threats
- Store alerts
- Visualize attack patterns

The goal is to showcase **end-to-end system design** involving backend, database, and frontend integration.

---

## ⚙️ Features

- 🔄 Real-time alert updates (auto-refresh every few seconds)
- 📊 Dynamic attack analytics (chart visualization)
- 🚨 Threat classification (Attack, DDoS, Login Attempt, etc.)
- 🎨 Clean dashboard UI with modern design
- 🧠 Rule-based threat detection system
- 🔁 Live data simulation using collector

---

## 🏗️ Project Architecture

### Components

- **Collector (`collector.py`)**
  - Generates simulated attack logs
  - Mimics incoming network traffic

- **Detector (`detector.py`)**
  - Processes logs and identifies threats
  - Converts raw logs into structured alerts

- **Database (MySQL)**
  - Stores alerts and processed threat data

- **Backend (`app.py`)**
  - Flask-based API
  - Serves alert data to frontend

- **Frontend**
  - Displays alerts in real-time
  - Visualizes attack types using charts

---

## 🗄️ Database Schema

```sql
CREATE DATABASE threatintel;

USE threatintel;

CREATE TABLE alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    matched_indicator VARCHAR(255),
    log_line TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);