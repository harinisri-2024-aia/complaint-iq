# 💚 ComplaintIQ
### Explainable Complaint Triage & Case-Brief Assistant for Financial Institutions

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=13C982&center=true&vCenter=true&width=750&lines=Turning+Customer+Complaints+into+Intelligence;Explainable+AI+%7C+Natural+Language+Processing;Detect.+Analyze.+Prioritize.+Resolve." alt="Animated typing banner" />

<br/>

**An AI-powered financial complaint intelligence platform built using NLP, Machine Learning and Deep Learning.**

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

</div>

---

## 🌱 About the Project

Financial institutions receive thousands of customer complaints containing lengthy narratives, hidden issues, sensitive information and potential fraud indicators.

Manually understanding, categorizing and prioritizing these complaints can be time-consuming.

**ComplaintIQ** addresses this challenge through an integrated NLP-powered workflow that transforms unstructured customer complaints into structured, explainable insights.

It helps identify the actual complaint, extract important information, analyze emotional indicators, flag suspicious patterns and recommend case priorities.

This project represents my journey of transforming five units of NLP learning into a practical application.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📝 Complaint Intelligence | Process individual complaints and upload CSV files for batch analysis |
| 🛡️ PII Protection | Detect and mask sensitive information such as phone numbers, emails and card numbers |
| 📄 AI Case Brief | Generate concise complaint summaries and identify important issue-related sentences |
| 🧠 Emotion Analysis | Analyze emotions, financial hardship and urgency |
| 🚨 Fraud Intelligence | Identify suspicious patterns and highlight supporting evidence |
| ⚡ Smart Priority Queue | Assign P1, P2 and P3 priorities with transparent explanations |
| 📊 Manager Dashboard | Visualize complaint trends, issue distributions and emerging keywords |
| 🔍 Explainable Predictions | Understand classification results through contributing words and evidence |
| 📚 My NLP Lab | Explore five NLP learning units and their practical implementations |
| 📁 Case Management | Search, filter and manage processed complaint records |

## 🧠 My NLP Learning Journey – From Concepts to Implementation

One of the most meaningful parts of ComplaintIQ is connecting the concepts I learned to actual application functionality.

### Unit 01 – NLP Foundations
- Text data and preprocessing
- Text normalization and tokenization
- Extractive summarization
- Ticket routing

**Application:** Complaint preprocessing and case-brief generation.

### Unit 02 – Text Processing & Rule-Based NLP
- Regular expressions
- Rule-based classification
- PII masking
- Issue-line detection
- Top-word extraction and complaint drivers

**Application:** Privacy protection and important complaint sentence extraction.

### Unit 03 – Sentiment & Emotion Analysis
- Lexicon-based analysis
- Negation handling
- Booster words
- Contrastive 'but' rules
- VADER
- Ekman and Plutchik emotion models

**Application:** Complaint-specific emotion, hardship and urgency analysis.

### Unit 04 – Machine Learning for NLP
- CountVectorizer
- Multinomial Naive Bayes
- Noun phrase extraction
- Fraud detection
- Explainable classification

**Application:** Complaint classification and fraud intelligence.

### Unit 05 – Deep Learning for NLP
- Word embeddings
- LSTM and BiLSTM
- TimeDistributed layers
- Encoder-decoder architecture
- Goal-oriented conversational bots

**Application:** Deep-learning-based complaint classification, entity extraction and guided complaint intake.

## ⚙️ Technology Stack

**Frontend**
- React.js
- Vite
- Recharts
- CSS / Responsive UI

**Backend**
- Python
- FastAPI
- REST API

**Database**
- SQLite
- SQLAlchemy

**Natural Language Processing**
- spaCy
- NLTK
- VADER
- Regular Expressions

**Machine Learning & Deep Learning**
- Scikit-learn
- CountVectorizer
- Multinomial Naive Bayes
- TensorFlow / Keras
- LSTM / BiLSTM

**Data Processing & Evaluation**
- Pandas
- NumPy
- Seqeval
- ROUGE

## 🔄 How ComplaintIQ Works

```text
       CUSTOMER COMPLAINT
                |
                v
       TEXT PREPROCESSING
                |
                v
          PII SHIELD
       (Mask Sensitive Data)
                |
                v
       PARALLEL NLP ANALYSIS
                |
       +--------+---------+
       |        |         |
       v        v         v
   Product   Emotion    Fraud
   & Issue   Analysis   Detection
   Analysis
       |        |         |
       +--------+---------+
                |
                v
       ENTITY EXTRACTION
                |
                v
        PRIORITY ENGINE
                |
                v
          CASE BRIEF
                |
                v
       DATABASE & DASHBOARD
```

## 📊 Dataset

**Primary Dataset:** CFPB Consumer Complaint Database

Source: https://www.consumerfinance.gov/data-research/consumer-complaints/

The dataset provides consumer complaint narratives and associated product and issue information.

The project uses complaint narratives for NLP preprocessing, classification and evaluation.

Additional data preparation includes:
- Stratified dataset sampling
- Training and testing splits
- Synthetic PII injection for privacy testing
- Manually annotated examples for selected NLP tasks

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone <YOUR_COMPLAINTIQ_GITHUB_URL>
cd ComplaintIQ
```

### 2. Backend Setup

```bash
cd backend

python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
uvicorn main:app --reload
```

API documentation (default FastAPI URL):

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local Vite URL displayed in your terminal.

**Note:** Adjust directory names, entry-point names and configuration according to the actual repository structure.

## 🎯 Project Objectives

- Apply NLP concepts to a practical financial technology problem.
- Explore explainable Machine Learning and Deep Learning.
- Improve complaint understanding through automated text analysis.
- Implement privacy-aware complaint processing.
- Connect academic learning with real-world software development.

## ⚠️ Important Limitations

- The primary dataset is English-language and US-centric.
- Dataset labels may contain noise.
- Fraud indicators are risk signals, not proof of fraud.
- Emotion and hardship scores are analytical estimates, not definitive assessments.
- Priority recommendations support human agents and do not replace human decisions.
- Model performance must be evaluated on held-out data before operational use.

## 🔮 Future Enhancements

- Advanced transformer-based complaint classification.
- DistilBERT integration.
- Improved multilingual complaint processing.
- More advanced entity extraction.
- Enhanced model monitoring and evaluation.
- Production deployment and PostgreSQL integration.

## 💚 Learning Resources

The NLP concepts and practical learning materials behind this project are available in my learning repository.

📚 **NLP Resources & Notebooks:**

https://github.com/harinisri-2024-aia/nlp_resources

## 👩‍💻 Developer

**Harini Sri N D**

B.Tech – Artificial Intelligence and Data Science

KGiSL Institute of Technology

Interested in Artificial Intelligence, Natural Language Processing, Machine Learning, Deep Learning and UI/UX Design.

---

<div align="center">

### ✨ Learning. Building. Experimenting. Improving.

**ComplaintIQ – Turning Unstructured Complaints into Explainable Intelligence.**

Built with 💚 through continuous learning and practical implementation.

</div>