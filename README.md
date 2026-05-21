# 📩 SMS ETL Pipeline

A Python-based ETL pipeline that processes the SMSSpamCollection dataset and stores data across multiple databases:

- **Ham messages** → PostgreSQL
- **Spam messages** → MongoDB

This project demonstrates practical data engineering concepts including:

- Data extraction and transformation
- Multi-database integration
- Structured and unstructured storage
- ETL workflow design
- Data preprocessing with Pandas

---

## 🛠️ Tech Stack

- Python
- Pandas
- PostgreSQL
- MongoDB
- Psycopg2
- PyMongo
- Python-dotenv

---

## 📁 Project Structure

```bash
sms-etl-pipeline/
│
├── Datasets/
│   └── SMSSpamCollection
│
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

---

## 📚 Dataset

This project uses the **SMS Spam Collection Dataset**, containing labeled SMS messages classified as:

- ✅ `ham` → legitimate messages
- 🚫 `spam` → unwanted/spam messages

---

## 🔄 ETL Workflow

### Extract
- Read SMS dataset using Pandas

### Transform
- Remove punctuation
- Calculate message length
- Clean text data
- Split ham and spam messages

### Load
- Store ham messages in PostgreSQL
- Store spam messages in MongoDB

---

## 🏗 Database Architecture

| Data Type | Database |
|---|---|
| Ham Messages | PostgreSQL |
| Spam Messages | MongoDB |

This approach demonstrates a simple example of **polyglot persistence** using SQL and NoSQL databases together.

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
POSTGRES_DATABASE=SMS
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

MONGO_URI=mongodb://localhost:27017/
```

---

## ⚙ Installation

### Clone repository

```bash
git clone https://github.com/SamiraSiavash/sms-etl-pipeline.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Run the Project

```bash
python main.py
```

---

## ✨ Features

- Batch insert into PostgreSQL
- MongoDB document storage
- Environment variable configuration
- Data cleaning pipeline
- Type hints and modular functions
- Production-style project structure

---

## 🚀 Future Improvements

- Docker support
- Docker Compose
- Apache Airflow orchestration
- Logging system
- Unit testing
- Data validation

---

## 👩‍💻 Author

**Samira Siavash**

🔗 GitHub: [https://github.com/SamiraSiavash](https://github.com/SamiraSiavash)

🔗 LinkedIn: [https://linkedin.com/in/samira-siavash](https://linkedin.com/in/samira-siavash)
