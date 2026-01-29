
```
# 🌐 Website-Based AI Chatbot

This project is a **website-based AI chatbot** that allows users to input a website URL and ask questions **strictly based on the content of that website**.

The system prevents hallucinations by answering **only from retrieved website data** and returns a fixed response when the answer is not available.

---

## 🔹 Features

- Website crawling and content extraction
- Text cleaning and chunking
- Embedding generation using Sentence Transformers
- Local vector-based similarity search (no external vector DB)
- Strict, website-only question answering
- Session-based conversational memory
- Streamlit-based user interface

---

## 🔹 Tech Stack

- **Python 3.14**
- **Streamlit** – Web interface
- **Requests** – Website fetching
- **BeautifulSoup (bs4)** – HTML parsing
- **Sentence-Transformers** – Text embeddings
- **NumPy & Scikit-learn** – Vector similarity search
- **Pickle** – Local persistence
- **Arch Linux compatible (PEP 668 safe)**

---

## 🔹 Project Structure

```

├── app.py              # Streamlit application
├── crawler.py          # Website crawling & text extraction
├── chunker.py          # Text cleaning and chunking
├── embeddings.py       # Local vector database (no ChromaDB)
├── qa.py               # Question answering logic
├── memory.py           # Session-based conversation memory
├── requirements.txt    # Dependencies
├── README.md           # Project documentation
└── venv/               # Virtual environment (not uploaded)

````

---

## 🔹 How It Works

1. User enters a website URL
2. Website content is crawled and cleaned
3. Text is split into overlapping chunks
4. Chunks are converted into embeddings
5. Embeddings are stored locally
6. User question is embedded and matched using cosine similarity
7. Most relevant chunks are returned as the answer
8. If no relevant content is found, a fixed fallback message is shown

**Fallback message:**

> _"The answer is not available on the provided website."_

---

## 🔹 How to Run

### 1️⃣ Install system dependencies (Arch Linux)

```bash
sudo pacman -S python-streamlit python-beautifulsoup4 python-lxml python-scikit-learn
````

### 2️⃣ Run the application

```bash
streamlit run app.py
```

### 3️⃣ Open browser

Streamlit will automatically open the app in your browser.

---

## 🔹 Memory Handling

* The chatbot uses **session-based memory**
* Previous questions and answers are stored during the active session
* Memory is cleared when the page is refreshed
* No user data is persisted permanently

---

## 🔹 Design Decisions

* ChromaDB was avoided due to compatibility issues with **Python 3.14** and **Pydantic**
* A lightweight local vector store was implemented instead
* This approach ensures **stability, simplicity, and full control**

---

## 🔹 Limitations

* Answers are **extractive** (no generative LLM)
* Works best with **text-heavy websites**
* Memory is **session-only**

---

## 🔹 Future Improvements

* Add LLM-based answer generation
* Support multiple websites
* Improve UI styling
* Add long-term memory

---

## 🔹 Author

Built by **me** 😅

```
```


