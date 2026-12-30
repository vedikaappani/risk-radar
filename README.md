

# Risk Radar 🛡️
> **Not a form filled once—a trust record that stays current.**  
> Risk Radar creates a **dynamic cybersecurity passport** for every vendor: a living profile that brings assessments, evidence, explainable trust scores, and security history into one place.

**Theme:** Cybersecurity | **Built for:** Innerve 11 (AIT Pune)

---

## 📌 Problem Statement
**How might companies know whether a vendor is still safe to trust today, not just on the day it was onboarded?**

* **Lack of Risk Tracking:** Limited continuous security monitoring leads to increased third-party data breaches.
* **Fragmented Evidence:** Compliance certificates and security policies are dispersed and difficult to verify.
* **Delayed Detection:** Manual follow-ups slow down the identification of emerging vendor risks.

> *"One weak vendor can expose a company's data and systems."*

### 🎯 Target Users
* **IT Companies** | **Healthcare Organizations** | **E-Commerce Businesses** | **Banks & Financial Institutions**

---

## 💡 Proposed Solution
**Risk Radar** replaces one-time vendor onboarding checklists with continuous trust tracking:
1. **Continuous Security Monitoring:** Monitors vendor systems and networks 24/7 to identify vulnerabilities early.
2. **Third-Party Risk Assessment:** Evaluates vendors and external partners for potential security risks.
3. **Automated Alerts & Notifications:** Sends instant alerts when unusual activities, expiring documents, or security breaches occur.
4. **Data Protection & Encryption:** Protects sensitive business and vendor evidence from unauthorized access.

---

## 🖥️ Dashboard Preview (Vendor Trust Passport)
Risk Radar gives security teams an instant overview of who needs attention first:
* **Trust Passport Score Card (0–100):** Displays real-time vendor posture (e.g., *82 / 100*), verified certificates (*ISO 27001 verified*), upcoming expirations (*Security policy expires in 20 days*), and quarter-over-quarter score trends.
* **Vendor Radar Table:** Categorizes vendors by **Evidence Status** (`Verified`, `Pending`, `Expired`) and **Risk Level** (`Low risk`, `Review`, `High risk`).
* **Actionable Alerts:** Flags immediate risks (e.g., *"Alert: Vendor C certificate expired. Request a new one."*).

---

## ✨ Key Features & Innovation
* **Dynamic Passport:** Living vendor profile that updates automatically as evidence changes.
* **Evidence-Linked Score:** Every point is explained and displays its verification status (`answers → matching evidence → verification → explainable score`).
* **Change Tracking:** Automated alerts for expiring documents and security posture changes.
* **Security History:** Records each vendor's security improvement and audit trail over time.

---

## 🏗️ System Architecture & Workflow
```text
Vendor Registration
       │
       ▼
Assessment + Evidence Upload
       │
       ▼
Rule-Based Scoring Engine (`scanner.py`)
       │
       ▼
Dynamic Trust Passport Generated
       │
       ▼
Company Dashboard + Automated Alerts

---

### 🛠️ Proposed Tech Stack
| Layer | Technology |
| :--- | :--- |
| **Frontend** | React.js |
| **Backend** | Python (FastAPI) |
| **Core Scanner** | Python (`scanner.py`) |
| **Database** | PostgreSQL |
| **Evidence Storage** | S3-compatible object storage |
| **Scoring Engine** | Rule-based, explainable scoring |
| **Security** | Role-based access control (RBAC) & encryption |
| **Alerts** | Scheduled jobs + email notifications |

---

## 📈 Impact, Feasibility & Rollout Plan
* **For Companies:** Spot weak vendors sooner and make better procurement decisions.
* **For Vendors:** Fewer repeat follow-ups and a clear path to keep improving.
* **For Security Teams:** Less manual chasing and one centralized place to review evidence.
* **Feasibility & Pilot Path:** Built on a standard web stack starting with rule-based scoring; launching with a **pilot of 1 company and 5 vendors**, then expanding based on feedback.
* **Proposed Revenue Model:** Company subscription (to be validated during the pilot).

---

## 🚀 Current Progress (Innerve 11 — Round 1)
* ✅ Complete system architecture, UI dashboard mockup, and explainable scoring logic finalized.
* ✅ Core Python risk-scanning prototype (`scanner.py`) built for Round 1 proof-of-concept.
* 🔜 Full FastAPI + React.js dashboard implementation, S3 evidence storage, and automated alert jobs.
*
