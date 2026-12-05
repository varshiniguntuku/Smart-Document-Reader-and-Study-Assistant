from flask import Flask, render_template, request, redirect, session, jsonify, send_file
from gtts import gTTS
from deep_translator import GoogleTranslator
from groq import Groq

import os
import pdfplumber
import uuid
import sqlite3
import json
import csv
import io
import re
from datetime import datetime, date

from dotenv import load_dotenv

load_dotenv()

# Optional OCR support
try:
    from PIL import Image
    import pytesseract
    import pdf2image
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False

# Optional DOCX export
try:
    from docx import Document as DocxDocument
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

# Optional PDF export
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet
    PDF_EXPORT_AVAILABLE = True
except ImportError:
    PDF_EXPORT_AVAILABLE = False

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")


# ---------------- GROQ ----------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# ---------------- FOLDERS ----------------
UPLOAD_FOLDER = "uploads"
STATIC_FOLDER = "static"
DB_PATH = "smartdoc.db"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(STATIC_FOLDER, exist_ok=True)

USER_FILE = "users.txt"


# ---------------- LANGUAGE MAP ----------------
LANG_MAP = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-cn"
}


# ---------------- DATABASE SETUP ----------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            filename TEXT NOT NULL,
            original_name TEXT,
            upload_time TEXT NOT NULL,
            page_count INTEGER DEFAULT 0,
            word_count INTEGER DEFAULT 0,
            language TEXT DEFAULT 'English'
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS quiz_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            doc_id INTEGER,
            score INTEGER DEFAULT 0,
            total INTEGER DEFAULT 0,
            attempt_time TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------------- DOCUMENT HISTORY ----------------
def save_document_history(username, filename, original_name, page_count, word_count, language):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO documents (username, filename, original_name, upload_time, page_count, word_count, language)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (username, filename, original_name, datetime.now().strftime("%Y-%m-%d %H:%M"), page_count, word_count, language))
    doc_id = c.lastrowid
    conn.commit()
    conn.close()
    return doc_id


def get_document_history(username):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        SELECT id, original_name, upload_time, page_count, word_count, language
        FROM documents WHERE username=? ORDER BY upload_time DESC LIMIT 20
    """, (username,))
    rows = c.fetchall()
    conn.close()
    return rows


def save_quiz_progress(username, doc_id, score, total):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        INSERT INTO quiz_progress (username, doc_id, score, total, attempt_time)
        VALUES (?, ?, ?, ?, ?)
    """, (username, doc_id, score, total, datetime.now().strftime("%Y-%m-%d %H:%M")))
    conn.commit()
    conn.close()


def get_quiz_progress(username):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        SELECT qp.score, qp.total, qp.attempt_time, d.original_name
        FROM quiz_progress qp
        LEFT JOIN documents d ON qp.doc_id = d.id
        WHERE qp.username=? ORDER BY qp.attempt_time DESC LIMIT 10
    """, (username,))
    rows = c.fetchall()
    conn.close()
    return rows


# ---------------- USER FUNCTIONS ----------------
def save_user(username, password):
    with open(USER_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username},{password}\n")


def check_user(username, password):
    if not os.path.exists(USER_FILE):
        return False
    with open(USER_FILE, "r", encoding="utf-8") as f:
        for line in f:
            data = line.strip().split(",")
            if len(data) != 2:
                continue
            u, p = data
            if u == username and p == password:
                return True
    return False


# ---------------- PDF TEXT EXTRACTION (with OCR fallback) ----------------
def extract_text(pdf_path):
    text = ""
    page_count = 0
    try:
        with pdfplumber.open(pdf_path) as pdf:
            page_count = len(pdf.pages)
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print("PDF Extraction Error:", e)

    if not text.strip() and OCR_AVAILABLE:
        try:
            images = pdf2image.convert_from_path(pdf_path)
            page_count = len(images)
            for img in images:
                ocr_text = pytesseract.image_to_string(img)
                text += ocr_text + "\n"
        except Exception as e:
            print("OCR Error:", e)

    return text.strip(), page_count


def extract_text_by_page_range(pdf_path, start_page, end_page):
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            total = len(pdf.pages)
            start = max(0, start_page - 1)
            end = min(total, end_page)
            for i in range(start, end):
                page_text = pdf.pages[i].extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print("Page Range Extraction Error:", e)
    return text.strip()


# ---------------- TRANSLATION ----------------
def translate_text(text, target_lang_code):
    try:
        translated = GoogleTranslator(
            source="auto",
            target=target_lang_code
        ).translate(text)
        return translated
    except Exception as e:
        print("Translation Error:", e)
        return text


# ---------------- AI CALL ----------------
def ai_call(messages, temperature=0.3):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=temperature
    )
    return response.choices[0].message.content


# ---------------- SUMMARY ----------------
def generate_summary(text, mode="simple"):
    if mode == "detailed":
        prompt = f"""
ONLY use the text below. Write a detailed, structured summary.

TEXT:
{text}

TASK:
Write a detailed summary with:
1. Main Topic (1 sentence)
2. Key Points (5-7 bullet points)
3. Important Details (2-3 paragraphs)
4. Conclusion (1-2 sentences)

Use clear headings for each section.
"""
    else:
        prompt = f"""
ONLY use the text below.

TEXT:
{text}

TASK:
Summarize this in 4 short clear sentences.

RULES:
- Do not add outside information
- Keep it concise
"""
    return ai_call([{"role": "user", "content": prompt}])


# ---------------- AI INSIGHTS ----------------
def generate_insights(text):
    prompt = f"""
Analyze the following text and return a JSON object with these fields:
- "entities": list of up to 10 key named entities (people, places, organizations, dates)
- "topics": list of up to 6 main topics/themes
- "sentiment": one of "Positive", "Negative", "Neutral", "Mixed"
- "sentiment_reason": one sentence explaining the sentiment
- "key_facts": list of up to 5 important facts or statistics

Return ONLY valid JSON, no extra text.

TEXT:
{text[:8000]}
"""
    raw = ai_call([{"role": "user", "content": prompt}])
    try:
        match = re.search(r'\{.*\}', raw, re.DOTALL)
        if match:
            return json.loads(match.group())
    except Exception as e:
        print("Insights parse error:", e)
    return {
        "entities": [],
        "topics": [],
        "sentiment": "Neutral",
        "sentiment_reason": "Could not analyze sentiment.",
        "key_facts": []
    }


# ---------------- QUIZ ----------------
def generate_quiz(text):
    prompt = f"""
ONLY use the text below.

Create exactly 5 MCQs with explanations.

FORMAT (follow exactly):

Q: question
A) option
B) option
C) option
D) option
Answer: A
Explanation: brief explanation of why this answer is correct

TEXT:
{text}
"""
    raw = ai_call([{"role": "user", "content": prompt}])
    lines = raw.split("\n")
    quiz = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("Q:"):
            try:
                question = line[2:].strip()
                options = []
                for j in range(1, 5):
                    option_line = lines[i + j].strip()
                    options.append(option_line[3:].strip())
                answer = lines[i + 5].split(":")[1].strip()
                explanation = ""
                if i + 6 < len(lines) and lines[i + 6].strip().startswith("Explanation:"):
                    explanation = lines[i + 6].split(":", 1)[1].strip()
                    i += 7
                else:
                    i += 6
                quiz.append((question, options, answer, explanation))
            except:
                i += 1
        else:
            i += 1
    return quiz[:5]


# ---------------- FLASHCARDS ----------------
def generate_flashcards(text):
    prompt = f"""
ONLY use the text below.

Create exactly 8 flashcards for studying.

FORMAT (follow exactly):

FRONT: term or question
BACK: definition or answer

TEXT:
{text}
"""
    raw = ai_call([{"role": "user", "content": prompt}])
    lines = raw.split("\n")
    cards = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("FRONT:"):
            front = line[6:].strip()
            back = ""
            if i + 1 < len(lines) and lines[i + 1].strip().startswith("BACK:"):
                back = lines[i + 1].strip()[5:].strip()
                i += 2
            else:
                i += 1
            if front and back:
                cards.append({"front": front, "back": back})
        else:
            i += 1
    return cards[:8]


# ---------------- DOCUMENT COMPARISON ----------------
def compare_documents(text1, text2):
    prompt = f"""
Compare these two documents and provide a structured analysis.

DOCUMENT 1:
{text1[:4000]}

DOCUMENT 2:
{text2[:4000]}

Provide:
1. Common Topics (bullet points)
2. Unique to Document 1 (bullet points)
3. Unique to Document 2 (bullet points)
4. Key Differences (bullet points)
5. Overall Similarity: percentage estimate and brief explanation

Be specific and concise.
"""
    return ai_call([{"role": "user", "content": prompt}])


# ---------------- LANDING ----------------
@app.route("/")
def landing():
    if "user" in session:
        return redirect("/home")
    return render_template("landing.html")


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if check_user(username, password):
            session["user"] = username
            return redirect("/home")
        else:
            error = "Invalid username or password"
    return render_template("login.html", error=error)


# ---------------- SIGNUP ----------------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if os.path.exists(USER_FILE):
            with open(USER_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    data = line.strip().split(",")
                    if len(data) != 2:
                        continue
                    u = data[0]
                    if u == username:
                        error = "User already exists"
                        return render_template("signup.html", error=error)
        save_user(username, password)
        session["user"] = username
        return redirect("/home")
    return render_template("signup.html", error=error)


# ---------------- HOME ----------------
@app.route("/home", methods=["GET", "POST"])
def home():
    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":
        language = request.form["lang"]
        file = request.files.get("pdf")

        if not file or file.filename == "":
            return "Please upload a PDF"

        original_name = file.filename
        filename = str(uuid.uuid4()) + ".pdf"
        pdf_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(pdf_path)

        extracted_text, page_count = extract_text(pdf_path)

        if not extracted_text:
            return "Could not extract text from PDF. Try a text-based PDF."

        extracted_text = extracted_text[:15000]
        word_count = len(extracted_text.split())

        session["text"] = extracted_text
        session["pdf_path"] = pdf_path
        session["pdf_filename"] = original_name
        session["page_count"] = page_count

        doc_id = save_document_history(
            session["user"], filename, original_name,
            page_count, word_count, language
        )
        session["doc_id"] = doc_id

        target_lang_code = LANG_MAP[language]

        translated_text = ""
        chunk_size = 3000
        for i in range(0, len(extracted_text), chunk_size):
            chunk = extracted_text[i:i + chunk_size]
            translated_chunk = translate_text(chunk, target_lang_code)
            translated_text += translated_chunk + " "

        audio_path = os.path.join(STATIC_FOLDER, "output.mp3")
        audio_ready = False
        audio_error = None
        try:
            tts = gTTS(text=translated_text, lang=target_lang_code)
            tts.save(audio_path)
            audio_ready = True
        except Exception as tts_err:
            audio_error = "Audio generation failed (Google TTS rate limit). Please wait a minute and try again."
            print("TTS Error:", tts_err)

        session["chat"] = []

    recent = get_document_history(session["user"])
    return render_template(
        "index.html",
        audio_ready=audio_ready if request.method == "POST" else False,
        audio_error=audio_error if request.method == "POST" else None,
        recent_docs=recent
    )


# ---------------- SUMMARY ----------------
@app.route("/summary")
def summary():
    text = session.get("text")
    if not text:
        return redirect("/home")
    mode = request.args.get("mode", "simple")
    lang = request.args.get("lang", "English")
    try:
        summary_text = generate_summary(text, mode)
        # Translate if not English
        if lang != "English" and lang in LANG_MAP:
            lang_code = LANG_MAP[lang]
            # Translate in chunks to avoid limits
            chunks = [summary_text[i:i+3000] for i in range(0, len(summary_text), 3000)]
            translated = ""
            for chunk in chunks:
                translated += translate_text(chunk, lang_code)
            summary_text = translated
    except Exception as e:
        return str(e)

    # Generate summary audio (gTTS) — same way as home page
    lang_code = LANG_MAP.get(lang, "en")
    audio_path = os.path.join(STATIC_FOLDER, "summary_audio.mp3")
    audio_ready = False
    try:
        import re as _re
        # Process line by line: headings get a period appended so gTTS pauses naturally
        tts_lines = []
        for line in summary_text.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            # Detect markdown headings (# ## ### or bold-style **text**)
            if stripped.startswith("#"):
                heading = _re.sub(r'^#+\s*', '', stripped)  # strip leading # symbols
                heading = heading.strip("*").strip()
                if heading:
                    tts_lines.append(heading + ".")   # period = TTS sentence pause
            else:
                # Strip remaining markdown symbols from normal lines
                clean_line = _re.sub(r'^[\*\-•]\s*', '', stripped)
                clean_line = _re.sub(r'\*+', '', clean_line).strip()
                if clean_line:
                    tts_lines.append(clean_line)
        clean_text = " ".join(tts_lines)
        clean_text = _re.sub(r'\s+', ' ', clean_text).strip()
        tts = gTTS(text=clean_text[:5000], lang=lang_code)
        tts.save(audio_path)
        audio_ready = True
    except Exception as tts_err:
        print("Summary TTS Error:", tts_err)

    return render_template(
        "summary.html",
        summary=summary_text,
        mode=mode,
        lang=lang,
        filename=session.get("pdf_filename", "document"),
        audio_ready=audio_ready
    )


# ---------------- SUMMARY AUDIO ----------------
@app.route("/summary_audio")
def summary_audio():
    """Serve the generated summary audio file."""
    audio_path = os.path.join(STATIC_FOLDER, "summary_audio.mp3")
    if os.path.exists(audio_path):
        return send_file(audio_path, mimetype="audio/mpeg")
    return "No audio", 404


# ---------------- EXPORT SUMMARY ----------------
@app.route("/export_summary")
def export_summary():
    text = session.get("text")
    if not text:
        return redirect("/home")

    fmt = request.args.get("format", "txt")
    mode = request.args.get("mode", "simple")

    try:
        summary_text = generate_summary(text, mode)
    except Exception as e:
        return str(e)

    filename = session.get("pdf_filename", "summary").replace(".pdf", "")

    if fmt == "txt":
        buf = io.BytesIO(summary_text.encode("utf-8"))
        buf.seek(0)
        return send_file(buf, as_attachment=True,
                         download_name=f"{filename}_summary.txt",
                         mimetype="text/plain")

    elif fmt == "docx" and DOCX_AVAILABLE:
        doc = DocxDocument()
        doc.add_heading("Document Summary", 0)
        doc.add_paragraph(summary_text)
        buf = io.BytesIO()
        doc.save(buf)
        buf.seek(0)
        return send_file(buf, as_attachment=True,
                         download_name=f"{filename}_summary.docx",
                         mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document")

    elif fmt == "pdf" and PDF_EXPORT_AVAILABLE:
        buf = io.BytesIO()
        doc = SimpleDocTemplate(buf, pagesize=letter)
        styles = getSampleStyleSheet()
        story = [Paragraph("Document Summary", styles["Title"]),
                 Paragraph(summary_text.replace("\n", "<br/>"), styles["Normal"])]
        doc.build(story)
        buf.seek(0)
        return send_file(buf, as_attachment=True,
                         download_name=f"{filename}_summary.pdf",
                         mimetype="application/pdf")

    else:
        buf = io.BytesIO(summary_text.encode("utf-8"))
        buf.seek(0)
        return send_file(buf, as_attachment=True,
                         download_name=f"{filename}_summary.txt",
                         mimetype="text/plain")


# ---------------- SUMMARY BY PAGE RANGE ----------------
@app.route("/summary_range", methods=["POST"])
def summary_range():
    pdf_path = session.get("pdf_path")
    if not pdf_path:
        return redirect("/home")
    start = int(request.form.get("start_page", 1))
    end = int(request.form.get("end_page", 5))
    mode = request.form.get("mode", "simple")
    lang = request.form.get("lang", "English")
    range_text = extract_text_by_page_range(pdf_path, start, end)
    if not range_text:
        return render_template("summary.html",
                               summary="No text found in that page range.",
                               mode=mode, lang=lang,
                               filename=session.get("pdf_filename", "document"),
                               audio_ready=False)
    try:
        summary_text = generate_summary(range_text, mode)
        if lang != "English" and lang in LANG_MAP:
            lang_code = LANG_MAP[lang]
            chunks = [summary_text[i:i+3000] for i in range(0, len(summary_text), 3000)]
            translated = ""
            for chunk in chunks:
                translated += translate_text(chunk, lang_code)
            summary_text = translated
    except Exception as e:
        return str(e)

    lang_code = LANG_MAP.get(lang, "en")
    audio_path = os.path.join(STATIC_FOLDER, "summary_audio.mp3")
    audio_ready = False
    try:
        import re as _re
        tts_lines = []
        for line in summary_text.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            if stripped.startswith("#"):
                heading = _re.sub(r'^#+\s*', '', stripped).strip("*").strip()
                if heading:
                    tts_lines.append(heading + ".")
            else:
                clean_line = _re.sub(r'^[\*\-•]\s*', '', stripped)
                clean_line = _re.sub(r'\*+', '', clean_line).strip()
                if clean_line:
                    tts_lines.append(clean_line)
        clean_text = " ".join(tts_lines)
        clean_text = _re.sub(r'\s+', ' ', clean_text).strip()
        tts = gTTS(text=clean_text[:5000], lang=lang_code)
        tts.save(audio_path)
        audio_ready = True
    except Exception as tts_err:
        print("Summary Range TTS Error:", tts_err)

    return render_template(
        "summary.html",
        summary=summary_text,
        mode=mode, lang=lang,
        filename=session.get("pdf_filename", "document"),
        page_range=f"Pages {start}–{end}",
        audio_ready=audio_ready
    )


# ---------------- AI INSIGHTS ----------------
@app.route("/insights")
def insights():
    text = session.get("text")
    if not text:
        return redirect("/home")
    try:
        data = generate_insights(text)
    except Exception as e:
        return str(e)
    return render_template("insights.html", insights=data,
                           filename=session.get("pdf_filename", "document"))


# ---------------- QUIZ ----------------
@app.route("/quiz")
def quiz():
    text = session.get("text")
    if not text:
        return redirect("/home")
    try:
        quiz_data = generate_quiz(text)
    except Exception as e:
        return str(e)
    session["quiz"] = quiz_data
    return render_template("quiz.html", quiz=quiz_data)


# ---------------- SCORE ----------------
@app.route("/score", methods=["POST"])
def score():
    quiz = session.get("quiz", [])
    answers = request.form
    score_val = 0
    correct_count = 0
    wrong_count = 0
    unanswered_count = 0
    result = []

    for i, item in enumerate(quiz):
        q = item[0]
        options = item[1]
        correct = item[2]
        explanation = item[3] if len(item) > 3 else ""

        user_ans = answers.get(f"q{i}")

        if not user_ans:
            status = "unanswered"
            unanswered_count += 1
        elif user_ans == correct:
            status = "correct"
            correct_count += 1
            score_val += 1
        else:
            status = "wrong"
            wrong_count += 1

        result.append({
            "question": q,
            "options": options,
            "correct": correct,
            "user": user_ans,
            "status": status,
            "explanation": explanation
        })

    if session.get("user") and session.get("doc_id"):
        save_quiz_progress(session["user"], session["doc_id"], score_val, len(quiz))

    return render_template(
        "score.html",
        score=score_val,
        total=len(quiz),
        correct=correct_count,
        wrong=wrong_count,
        unanswered=unanswered_count,
        result=result
    )


# ---------------- FLASHCARDS ----------------
@app.route("/flashcards")
def flashcards():
    text = session.get("text")
    if not text:
        return redirect("/home")
    try:
        cards = generate_flashcards(text)
    except Exception as e:
        return str(e)
    session["flashcards"] = cards
    return render_template("flashcards.html", cards=cards,
                           filename=session.get("pdf_filename", "document"))


# ---------------- EXPORT FLASHCARDS CSV ----------------
@app.route("/export_flashcards")
def export_flashcards():
    cards = session.get("flashcards", [])
    if not cards:
        return redirect("/flashcards")
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Front", "Back"])
    for card in cards:
        writer.writerow([card["front"], card["back"]])
    output = io.BytesIO(buf.getvalue().encode("utf-8"))
    output.seek(0)
    filename = session.get("pdf_filename", "flashcards").replace(".pdf", "")
    return send_file(output, as_attachment=True,
                     download_name=f"{filename}_flashcards.csv",
                     mimetype="text/csv")


# ---------------- DOCUMENT COMPARISON ----------------
@app.route("/compare", methods=["GET", "POST"])
def compare():
    if "user" not in session:
        return redirect("/login")

    result = None
    error = None

    if request.method == "POST":
        file1 = request.files.get("pdf1")
        file2 = request.files.get("pdf2")

        if not file1 or not file2:
            error = "Please upload both PDFs."
        else:
            path1 = os.path.join(UPLOAD_FOLDER, str(uuid.uuid4()) + ".pdf")
            path2 = os.path.join(UPLOAD_FOLDER, str(uuid.uuid4()) + ".pdf")
            file1.save(path1)
            file2.save(path2)

            text1, _ = extract_text(path1)
            text2, _ = extract_text(path2)

            if not text1 or not text2:
                error = "Could not extract text from one or both PDFs."
            else:
                try:
                    result = compare_documents(text1, text2)
                except Exception as e:
                    error = str(e)

    return render_template("compare.html", result=result, error=error)


# ---------------- DOCUMENT HISTORY ----------------
@app.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")
    docs = get_document_history(session["user"])
    progress = get_quiz_progress(session["user"])
    return render_template("history.html", docs=docs, progress=progress)


# ---------------- CHATBOT ----------------
@app.route("/chatbot", methods=["GET"])
def chatbot():
    if "chat" not in session:
        session["chat"] = []
    return render_template("chatbot.html", chat=session["chat"])


# ---------------- CHATBOT AJAX ----------------
@app.route("/chatbot/send", methods=["POST"])
def chatbot_send():
    if "user" not in session:
        return jsonify({"error": "Not logged in"}), 401

    if "chat" not in session:
        session["chat"] = []

    pdf_text = session.get("text", "")
    data = request.get_json()
    user_msg = data.get("msg", "").strip()

    if not user_msg:
        return jsonify({"error": "Empty message"}), 400

    system_prompt = f"""
You are a smart AI assistant.

STRICT RULES:
1. ALWAYS reply ONLY in English.
2. If the answer exists in the PDF, use that information naturally.
3. If the answer is not in the PDF, answer normally using your own knowledge.
4. NEVER say "not in the PDF", "the PDF does not contain", "according to the document", or "based on the PDF".
5. NEVER reply in Hindi, Telugu, Tamil, or any other language.
6. Even if the PDF is in another language, translate mentally and answer ONLY in English.
7. Give direct answers naturally.

PDF CONTENT:
{pdf_text}
"""
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(session["chat"])
    messages.append({"role": "user", "content": user_msg})

    try:
        bot_reply = ai_call(messages, temperature=0.3)
    except Exception as e:
        bot_reply = str(e)

    history = session["chat"]
    history.append({"role": "user", "content": user_msg})
    history.append({"role": "assistant", "content": bot_reply})
    session["chat"] = history
    session.modified = True

    return jsonify({"reply": bot_reply})


# ---------------- NEW CHAT ----------------
@app.route("/new_chat")
def new_chat():
    session["chat"] = []
    return redirect("/chatbot")


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
