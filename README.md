# Smart Document Reader and Study Assistant

A web-based AI-powered application that transforms static PDF documents into interactive learning resources. It helps users understand lengthy documents through AI-generated summaries, quizzes, flashcards, multilingual translation, and an intelligent chatbot.

## Project Overview

Reading and revising lengthy documents can be time-consuming. This project provides a single platform where users can upload PDF documents, extract their content, generate learning materials, and interact with the information through an AI-powered chatbot.

The application also supports general queries, making the chatbot useful beyond document-related questions.

## Key Features

- **PDF Text Extraction:** Extracts text from uploaded PDF documents using pdfplumber.
- **OCR Support:** Extracts text from scanned PDFs using Tesseract OCR.
- **AI-Powered Summarization:** Generates simple and detailed summaries, including summaries for selected page ranges.
- **Multilingual Translation:** Translates document content into multiple languages.
- **Text-to-Speech:** Converts summaries and translated content into audio.
- **Quiz Generation:** Generates multiple-choice questions with explanations and tracks quiz progress.
- **Flashcard Generation:** Creates flashcards for quick learning and revision.
- **AI Document Insights:** Identifies important facts, topics, entities, and sentiment.
- **Document Comparison:** Compares two uploaded documents.
- **AI Chatbot:** Answers document-based questions and general queries through a conversational interface.
- **Export Functionality:** Exports summaries in TXT, PDF, and DOCX formats, and flashcards in CSV format.
- **User Authentication and History:** Supports user login, registration, and document-related history.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| AI Integration | Groq API |
| PDF Processing | pdfplumber |
| OCR | Tesseract, pytesseract, pdf2image |
| Translation | deep-translator |
| Text-to-Speech | gTTS |
| Database | SQLite |
| Document Export | python-docx, ReportLab |

## Getting Started

### Prerequisites

- Python 3.x
- Groq API key
- Tesseract OCR and Poppler (required for scanned PDF processing)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/varshiniguntuku/Smart-Document-Reader-and-Study-Assistant.git
```

**2. Navigate to the project directory**

```bash
cd Smart-Document-Reader-and-Study-Assistant
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
FLASK_SECRET_KEY=your_random_secret_key
```

**5. Run the application**

```bash
python app.py
```

**6. Open in your browser**

```text
http://127.0.0.1:5000
```

## Project Structure

```text
Smart-Document-Reader-and-Study-Assistant/
│
├── app.py
├── gen_index.py
├── write_index.py
├── write_new_index.py
├── requirements.txt
├── .gitignore
│
├── static/
│   └── images/
│
└── templates/
    ├── chatbot.html
    ├── compare.html
    ├── flashcards.html
    ├── history.html
    ├── index.html
    ├── insights.html
    ├── landing.html
    ├── login.html
    ├── quiz.html
    ├── score.html
    ├── signup.html
    └── summary.html
```

## Future Enhancements

- Improve document retrieval for more context-aware chatbot responses.
- Add support for additional document formats.
- Enhance document organization and personalized learning progress tracking.
