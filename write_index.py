html_parts = []
html_parts.append("""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<script>
(function(){var t=localStorage.getItem("theme")||"light";document.documentElement.setAttribute("data-theme",t);})();
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SmartDoc AI - Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
/* ===== CSS VARIABLES ===== */
:root {
  --bg: #f0f4ff;
  --sidebar-bg: #ffffff;
  --card-bg: #ffffff;
  --text: #1a1a2e;
  --text-muted: #64748b;
  --border: rgba(15,23,42,0.08);
  --accent: #5b5ef4;
  --accent-light: rgba(91,94,244,0.1);
  --accent-hover: #4f46e5;
  --navbar-bg: #ffffff;
  --input-bg: #f8f9ff;
  --hero-bg: #f0f4ff;
  --shadow: 0 2px 12px rgba(91,94,244,0.08);
  --shadow-lg: 0 8px 32px rgba(91,94,244,0.12);
}
[data-theme="dark"] {
  --bg: #080c14;
  --sidebar-bg: #0d1424;
  --card-bg: #0d1424;
  --text: #f1f5f9;
  --text-muted: #64748b;
  --border: rgba(255,255,255,0.07);
  --accent: #6366f1;
  --accent-light: rgba(99,102,241,0.12);
  --accent-hover: #818cf8;
  --navbar-bg: #0d1424;
  --input-bg: rgba(255,255,255,0.04);
  --hero-bg: #080c14;
  --shadow: 0 2px 12px rgba(0,0,0,0.3);
  --shadow-lg: 0 8px 32px rgba(0,0,0,0.4);
}

/* ===== RESET ===== */
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
body {
  font-family: 'Inter', sans-serif;
  background: var(--bg);
  color: var(--text);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  transition: background 0.3s, color 0.3s;
}
a { text-decoration: none; color: inherit; }

/* ===== LAYOUT ===== */
.app-shell {
  display: flex;
  min-height: 100vh;
}

/* ===== SIDEBAR ===== */
.sidebar {
  width: 180px;
  min-width: 180px;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  z-index: 200;
  transition: background 0.3s;
  overflow-y: auto;
}
.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 20px 16px 16px;
  border-bottom: 1px solid var(--border);
}
.sidebar-logo-icon {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  color: white;
  flex-shrink: 0;
}
.sidebar-logo-text {
  font-size: 14px;
  font-weight: 800;
  color: var(--text);
  letter-spacing: -0.3px;
}
.sidebar-logo-text span { color: var(--accent); }

.sidebar-nav {
  flex: 1;
  padding: 12px 0;
}
.nav-item {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 9px 16px;
  font-size: 13px;
  font-weight: 500;
  color: var(--text-muted);
  border-radius: 0;
  transition: all 0.18s;
  cursor: pointer;
  position: relative;
}
.nav-item:hover {
  background: var(--accent-light);
  color: var(--accent);
}
.nav-item.active {
  background: var(--accent-light);
  color: var(--accent);
  font-weight: 600;
}
.nav-item.active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 3px;
  background: var(--accent);
  border-radius: 0 2px 2px 0;
}
.nav-icon { font-size: 15px; width: 18px; text-align: center; flex-shrink: 0; }

.sidebar-section-label {
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  color: var(--text-muted);
  padding: 12px 16px 4px;
  opacity: 0.6;
}

/* AI Card at bottom of sidebar */
.sidebar-ai-card {
  margin: 12px 10px;
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  border-radius: 12px;
  padding: 14px 12px;
  color: white;
}
.sidebar-ai-card .ai-card-icon { font-size: 20px; margin-bottom: 6px; }
.sidebar-ai-card .ai-card-title { font-size: 12px; font-weight: 700; margin-bottom: 4px; }
.sidebar-ai-card .ai-card-sub { font-size: 10px; opacity: 0.85; line-height: 1.4; }

.sidebar-bottom {
  padding: 12px 16px;
  border-top: 1px solid var(--border);
  display: flex;
  align-items: center;
  gap: 14px;
  justify-content: center;
}
.sidebar-bottom-btn {
  width: 28px;
  height: 28px;
  border-radius: 7px;
  border: 1px solid var(--border);
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  font-size: 13px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.18s;
}
.sidebar-bottom-btn:hover {
  background: var(--accent-light);
  color: var(--accent);
  border-color: var(--accent);
}

/* ===== MAIN WRAPPER ===== */
.main-wrapper {
  margin-left: 180px;
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

/* ===== TOP NAVBAR ===== */
.topnav {
  height: 60px;
  background: var(--navbar-bg);
  border-bottom: 1px solid var(--border);
  display: flex;
  align-items: center;
  padding: 0 28px;
  gap: 16px;
  position: sticky;
  top: 0;
  z-index: 100;
  transition: background 0.3s;
}
.topnav-brand {
  display: flex;
  align-items: center;
  gap: 8px;
  min-width: 0;
  flex-shrink: 0;
}
.topnav-search {
  flex: 1;
  max-width: 400px;
  margin: 0 auto;
  position: relative;
}
.topnav-search input {
  width: 100%;
  padding: 8px 14px 8px 36px;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--input-bg);
  color: var(--text);
  font-size: 13px;
  font-family: 'Inter', sans-serif;
  outline: none;
  transition: border-color 0.2s;
}
.topnav-search input:focus { border-color: var(--accent); }
.topnav-search input::placeholder { color: var(--text-muted); }
.topnav-search-icon {
  position: absolute;
  left: 11px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 13px;
  color: var(--text-muted);
  pointer-events: none;
}
.topnav-right {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-left: auto;
}
.topnav-btn {
  width: 34px;
  height: 34px;
  border-radius: 9px;
  border: 1px solid var(--border);
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  font-size: 15px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.18s;
}
.topnav-btn:hover { background: var(--accent-light); color: var(--accent); }
.topnav-user {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 600;
  color: var(--text);
}
.topnav-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
}

/* ===== MAIN CONTENT ===== */
.main-content {
  flex: 1;
  padding: 32px 32px 48px;
  overflow-x: hidden;
}

/* ===== HERO SECTION ===== */
.hero-section {
  display: flex;
  align-items: center;
  gap: 32px;
  margin-bottom: 40px;
  background: var(--card-bg);
  border-radius: 20px;
  padding: 36px 40px;
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
  overflow: hidden;
  position: relative;
  min-height: 260px;
}
.hero-left { flex: 1; min-width: 0; }
.hero-greeting {
  font-size: 13px;
  font-weight: 600;
  color: var(--accent);
  margin-bottom: 8px;
  letter-spacing: 0.2px;
}
.hero-title {
  font-size: 52px;
  font-weight: 900;
  line-height: 1.0;
  letter-spacing: -2.5px;
  margin-bottom: 4px;
  color: var(--text);
}
.hero-title-purple {
  font-size: 52px;
  font-weight: 900;
  line-height: 1.0;
  letter-spacing: -2.5px;
  color: var(--accent);
  margin-bottom: 16px;
}
.hero-subtitle {
  font-size: 14px;
  color: var(--text-muted);
  line-height: 1.6;
  max-width: 380px;
  margin-bottom: 24px;
}
.hero-upload-btn {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  padding: 14px 28px;
  background: linear-gradient(135deg, #6366f1, #4f46e5);
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  font-family: 'Inter', sans-serif;
  transition: all 0.25s;
  box-shadow: 0 6px 20px rgba(99,102,241,0.35);
}
.hero-upload-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 28px rgba(99,102,241,0.45);
}
.hero-upload-btn .btn-icon { font-size: 16px; }

/* Hero illustration */
.hero-right {
  flex-shrink: 0;
  width: 280px;
  height: 220px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}
.hero-illus-svg {
  width: 100%;
  height: 100%;
}

/* ===== ERROR / AUDIO BANNERS ===== */
.error-banner {
  background: rgba(239,68,68,0.1);
  border: 1px solid rgba(239,68,68,0.25);
  color: #ef4444;
  border-radius: 12px;
  padding: 12px 18px;
  font-size: 13px;
  font-weight: 500;
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.audio-section {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px 24px;
  margin-bottom: 28px;
  box-shadow: var(--shadow);
}
.audio-section h3 {
  font-size: 15px;
  font-weight: 700;
  margin-bottom: 12px;
  color: var(--text);
  display: flex;
  align-items: center;
  gap: 8px;
}
.audio-section audio {
  width: 100%;
  border-radius: 8px;
}

/* ===== TOOL CARDS ROW ===== */
.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}
.section-title {
  font-size: 17px;
  font-weight: 700;
  color: var(--text);
}
.section-link {
  font-size: 12px;
  font-weight: 600;
  color: var(--accent);
  transition: opacity 0.2s;
}
.section-link:hover { opacity: 0.7; }

.tools-row {
  display: flex;
  gap: 14px;
  overflow-x: auto;
  padding-bottom: 8px;
  margin-bottom: 32px;
  scrollbar-width: thin;
  scrollbar-color: var(--border) transparent;
}
.tools-row::-webkit-scrollbar { height: 4px; }
.tools-row::-webkit-scrollbar-track { background: transparent; }
.tools-row::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

.tool-card {
  flex-shrink: 0;
  width: 170px;
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 18px 16px;
  transition: all 0.22s cubic-bezier(0.16,1,0.3,1);
  cursor: pointer;
  position: relative;
  overflow: hidden;
}
.tool-card:hover {
  transform: translateY(-4px);
  border-color: var(--accent);
  box-shadow: var(--shadow-lg);
}
.tool-card-icon {
  width: 40px;
  height: 40px;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  margin-bottom: 12px;
}
.tool-card h4 {
  font-size: 13px;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 5px;
}
.tool-card p {
  font-size: 11px;
  color: var(--text-muted);
  line-height: 1.5;
  margin-bottom: 10px;
}
.tool-card-arrow {
  font-size: 14px;
  color: var(--accent);
  font-weight: 700;
}

/* Tool card color variants */
.tc-purple .tool-card-icon { background: rgba(99,102,241,0.12); }
.tc-green .tool-card-icon { background: rgba(34,197,94,0.12); }
.tc-amber .tool-card-icon { background: rgba(245,158,11,0.12); }
.tc-sky .tool-card-icon { background: rgba(14,165,233,0.12); }
.tc-pink .tool-card-icon { background: rgba(236,72,153,0.12); }
.tc-red .tool-card-icon { background: rgba(239,68,68,0.12); }

/* ===== BOTTOM TWO-COLUMN ===== */
.bottom-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin-bottom: 32px;
}
.bottom-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 22px 24px;
  box-shadow: var(--shadow);
}
.bottom-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}
.bottom-card-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--text);
}
.bottom-card-link {
  font-size: 12px;
  font-weight: 600;
  color: var(--accent);
}
.bottom-card-link:hover { opacity: 0.7; }

/* Recent activity */
.activity-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 0;
  border-bottom: 1px solid var(--border);
}
.activity-item:last-child { border-bottom: none; }
.activity-icon {
  width: 36px;
  height: 36px;
  border-radius: 9px;
  background: var(--accent-light);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  flex-shrink: 0;
}
.activity-info { flex: 1; min-width: 0; }
.activity-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--text);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.activity-time {
  font-size: 11px;
  color: var(--text-muted);
  margin-top: 2px;
}
.activity-empty {
  font-size: 13px;
  color: var(--text-muted);
  text-align: center;
  padding: 20px 0;
}

/* Momentum card */
.momentum-body {
  display: flex;
  align-items: flex-start;
  gap: 16px;
}
.momentum-steps { flex: 1; }
.momentum-step {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 7px 0;
  font-size: 13px;
  color: var(--text-muted);
}
.momentum-step .step-check {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  border: 2px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 10px;
  flex-shrink: 0;
  transition: all 0.2s;
}
.momentum-step.done .step-check {
  background: var(--accent);
  border-color: var(--accent);
  color: white;
}
.momentum-step.done { color: var(--text); font-weight: 500; }
.momentum-illus {
  width: 80px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* ===== FOOTER BAR ===== */
.footer-bar {
  border-top: 1px solid var(--border);
  padding: 14px 32px;
  text-align: center;
  font-size: 12px;
  color: var(--text-muted);
  background: var(--navbar-bg);
  font-style: italic;
}

/* ===== UPLOAD FORM (hidden) ===== */
.upload-form-hidden { display: none; }

/* ===== PROCESSING OVERLAY ===== */
#processing {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.55);
  z-index: 9999;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 16px;
}
#processing.show { display: flex; }
.proc-spinner {
  width: 48px;
  height: 48px;
  border: 4px solid rgba(255,255,255,0.2);
  border-top-color: #6366f1;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }
.proc-card {
  background: var(--card-bg);
  border-radius: 16px;
  padding: 28px 36px;
  text-align: center;
  box-shadow: 0 20px 60px rgba(0,0,0,0.4);
  min-width: 260px;
}
.proc-card h3 {
  font-size: 16px;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 6px;
}
#procText {
  font-size: 13px;
  color: var(--text-muted);
  margin-bottom: 16px;
}
.proc-bar-wrap {
  height: 6px;
  background: var(--border);
  border-radius: 999px;
  overflow: hidden;
}
#procFill {
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, #6366f1, #8b5cf6);
  border-radius: 999px;
  transition: width 0.4s ease;
}

/* ===== LANG SELECT ===== */
.lang-select {
  padding: 8px 12px;
  border-radius: 9px;
  border: 1px solid var(--border);
  background: var(--input-bg);
  color: var(--text);
  font-size: 13px;
  font-family: 'Inter', sans-serif;
  outline: none;
  cursor: pointer;
}
.lang-select:focus { border-color: var(--accent); }

/* ===== RESPONSIVE ===== */
@media (max-width: 900px) {
  .sidebar { display: none; }
  .main-wrapper { margin-left: 0; }
  .hero-right { display: none; }
  .hero-title, .hero-title-purple { font-size: 36px; }
  .bottom-grid { grid-template-columns: 1fr; }
}
@media (max-width: 600px) {
  .main-content { padding: 20px 16px 40px; }
  .hero-section { padding: 24px 20px; }
  .hero-title, .hero-title-purple { font-size: 28px; letter-spacing: -1.5px; }
}
</style>
</head>
<body>""")

html_parts.append("""
<div class="app-shell">

  <!-- SIDEBAR -->
  <aside class="sidebar">
    <div class="sidebar-logo">
      <div class="sidebar-logo-icon">&#10022;</div>
      <div class="sidebar-logo-text">Smart<span>Doc</span></div>
    </div>
    <nav class="sidebar-nav">
      <a href="/home" class="nav-item active">
        <span class="nav-icon">&#127968;</span> Home
      </a>
      <a href="/summary" class="nav-item">
        <span class="nav-icon">&#128196;</span> Summary
      </a>
      <a href="/quiz" class="nav-item">
        <span class="nav-icon">&#10067;</span> Quiz
      </a>
      <a href="/flashcards" class="nav-item">
        <span class="nav-icon">&#127183;</span> Flashcards
      </a>
      <a href="/insights" class="nav-item">
        <span class="nav-icon">&#129504;</span> AI Insights
      </a>
      <a href="/chatbot" class="nav-item">
        <span class="nav-icon">&#128172;</span> AI Chatbot
      </a>
      <a href="/compare" class="nav-item">
        <span class="nav-icon">&#128250;</span> Compare Docs
      </a>
      <div class="sidebar-section-label">Library</div>
      <a href="/history" class="nav-item">
        <span class="nav-icon">&#128193;</span> My Documents
      </a>
      <a href="/history" class="nav-item">
        <span class="nav-icon">&#128336;</span> History
      </a>
    </nav>
    <div class="sidebar-ai-card">
      <div class="ai-card-icon">&#129302;</div>
      <div class="ai-card-title">Study better with AI</div>
      <div class="ai-card-sub">Upload a doc and let AI do the heavy lifting.</div>
    </div>
    <div class="sidebar-bottom">
      <button class="sidebar-bottom-btn" id="themeBtn" onclick="toggleTheme()" title="Toggle theme">&#9728;</button>
      <button class="sidebar-bottom-btn" title="Notifications">&#128276;</button>
      <button class="sidebar-bottom-btn" title="Help">&#10067;</button>
    </div>
  </aside>

  <!-- MAIN WRAPPER -->
  <div class="main-wrapper">

    <!-- TOP NAVBAR -->
    <header class="topnav">
      <div class="topnav-brand">
        <div style="width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#6366f1,#8b5cf6);display:flex;align-items:center;justify-content:center;font-size:12px;color:white;">&#10022;</div>
        <span style="font-size:15px;font-weight:800;color:var(--text);letter-spacing:-0.3px;">SmartDoc <span style="color:var(--accent);">AI</span></span>
      </div>
      <div class="topnav-search">
        <span class="topnav-search-icon">&#128269;</span>
        <input type="text" placeholder="Search documents, tools..." />
      </div>
      <div class="topnav-right">
        <button class="topnav-btn" onclick="toggleTheme()" title="Toggle theme">&#9728;</button>
        <button class="topnav-btn" title="Notifications">&#128276;</button>
        <div class="topnav-user">
          <div class="topnav-avatar">{{ session.user[0]|upper if session.user else 'U' }}</div>
          <span>Hi, {{ session.user }}!</span>
        </div>
      </div>
    </header>

    <!-- MAIN CONTENT -->
    <main class="main-content">

      <!-- ERROR BANNER -->
      {% if audio_error %}
      <div class="error-banner">
        <span>&#9888;</span>
        <span>{{ audio_error }}</span>
      </div>
      {% endif %}

      <!-- AUDIO PLAYER -->
      {% if session.text %}
      <div class="audio-section">
        <h3><span>&#127911;</span> Audio Playback &mdash; {{ session.pdf_filename }}</h3>
        <audio controls>
          <source src="/static/output.mp3" type="audio/mpeg">
          Your browser does not support the audio element.
        </audio>
      </div>
      {% endif %}

      <!-- HERO -->
      <div class="hero-section">
        <div class="hero-left">
          <div class="hero-greeting">Welcome back, {{ session.user }}! &#128075;</div>
          <div class="hero-title">Study Smarter,</div>
          <div class="hero-title-purple">Not Harder.</div>
          <div class="hero-subtitle">Upload any PDF, DOCX, or TXT and instantly unlock AI-powered summaries, quizzes, flashcards, and more.</div>
          <button class="hero-upload-btn" id="uploadBtn" onclick="document.getElementById('fileInput').click()">
            <span class="btn-icon">&#128196;</span>
            Upload a Document &mdash; PDF, DOCX, TXT and more
          </button>
        </div>
        <div class="hero-right">
          <svg class="hero-illus-svg" viewBox="0 0 280 220" fill="none" xmlns="http://www.w3.org/2000/svg">
            <!-- Desk -->
            <rect x="20" y="160" width="240" height="12" rx="6" fill="#6366f1" opacity="0.18"/>
            <!-- Laptop base -->
            <rect x="80" y="130" width="120" height="32" rx="6" fill="#6366f1" opacity="0.25"/>
            <!-- Laptop screen -->
            <rect x="85" y="80" width="110" height="54" rx="6" fill="#6366f1" opacity="0.35"/>
            <rect x="90" y="85" width="100" height="44" rx="4" fill="#f0f4ff" opacity="0.9"/>
            <!-- Screen content lines -->
            <rect x="96" y="92" width="60" height="4" rx="2" fill="#6366f1" opacity="0.5"/>
            <rect x="96" y="100" width="88" height="3" rx="1.5" fill="#6366f1" opacity="0.25"/>
            <rect x="96" y="107" width="72" height="3" rx="1.5" fill="#6366f1" opacity="0.25"/>
            <rect x="96" y="114" width="50" height="3" rx="1.5" fill="#6366f1" opacity="0.2"/>
            <!-- Hinge -->
            <rect x="130" y="132" width="20" height="4" rx="2" fill="#6366f1" opacity="0.4"/>
            <!-- Student body -->
            <ellipse cx="60" cy="148" rx="22" ry="14" fill="#8b5cf6" opacity="0.2"/>
            <!-- Student head -->
            <circle cx="60" cy="118" r="18" fill="#8b5cf6" opacity="0.3"/>
            <circle cx="60" cy="118" r="14" fill="#6366f1" opacity="0.4"/>
            <!-- Face -->
            <circle cx="55" cy="116" r="2" fill="white" opacity="0.8"/>
            <circle cx="65" cy="116" r="2" fill="white" opacity="0.8"/>
            <path d="M55 123 Q60 127 65 123" stroke="white" stroke-width="1.5" stroke-linecap="round" fill="none" opacity="0.8"/>
            <!-- Lamp -->
            <line x1="220" y1="160" x2="220" y2="110" stroke="#6366f1" stroke-width="3" opacity="0.4"/>
            <line x1="220" y1="110" x2="200" y2="95" stroke="#6366f1" stroke-width="3" opacity="0.4"/>
            <ellipse cx="195" cy="93" rx="14" ry="8" fill="#fbbf24" opacity="0.5"/>
            <!-- Lamp glow -->
            <circle cx="195" cy="93" r="20" fill="#fbbf24" opacity="0.08"/>
            <!-- Books stack -->
            <rect x="22" y="148" width="30" height="8" rx="2" fill="#6366f1" opacity="0.5"/>
            <rect x="24" y="140" width="26" height="8" rx="2" fill="#8b5cf6" opacity="0.5"/>
            <rect x="26" y="132" width="22" height="8" rx="2" fill="#a78bfa" opacity="0.5"/>
            <!-- Floating sparkles -->
            <circle cx="170" cy="70" r="3" fill="#6366f1" opacity="0.6">
              <animate attributeName="opacity" values="0.6;0.1;0.6" dur="2s" repeatCount="indefinite"/>
            </circle>
            <circle cx="240" cy="90" r="2" fill="#8b5cf6" opacity="0.5">
              <animate attributeName="opacity" values="0.5;0.1;0.5" dur="2.5s" repeatCount="indefinite"/>
            </circle>
            <circle cx="150" cy="55" r="2.5" fill="#6366f1" opacity="0.4">
              <animate attributeName="opacity" values="0.4;0.1;0.4" dur="3s" repeatCount="indefinite"/>
            </circle>
            <!-- Stars -->
            <text x="230" y="65" font-size="12" fill="#6366f1" opacity="0.5">&#10022;</text>
            <text x="155" y="45" font-size="8" fill="#8b5cf6" opacity="0.4">&#10022;</text>
          </svg>
        </div>
      </div>

      <!-- HIDDEN UPLOAD FORM -->
      <form id="uploadForm" class="upload-form-hidden" method="POST" enctype="multipart/form-data" action="">
        <input type="file" id="fileInput" name="pdf" accept=".pdf,.docx,.txt" style="display:none" onchange="handleFileSelect(this)">
        <select name="lang" id="langSelect" class="lang-select">
          <option value="English">English</option>
          <option value="Hindi">Hindi</option>
          <option value="Telugu">Telugu</option>
          <option value="Tamil">Tamil</option>
          <option value="French">French</option>
          <option value="German">German</option>
          <option value="Spanish">Spanish</option>
          <option value="Japanese">Japanese</option>
          <option value="Korean">Korean</option>
          <option value="Chinese">Chinese</option>
        </select>
      </form>

      <!-- PROCESSING OVERLAY -->
      <div id="processing">
        <div class="proc-card">
          <div class="proc-spinner" id="proc-spinner"></div>
          <h3 style="margin-top:14px;">Processing your document</h3>
          <div id="procText">Extracting text...</div>
          <div class="proc-bar-wrap">
            <div id="procFill"></div>
          </div>
        </div>
      </div>

      <!-- TOOL CARDS -->
      <div class="section-header">
        <div class="section-title">&#128640; AI Tools</div>
      </div>
      <div class="tools-row">
        <a href="/summary" class="tool-card tc-purple" style="text-decoration:none;">
          <div class="tool-card-icon">&#128196;</div>
          <h4>AI Summaries</h4>
          <p>Instant simple or detailed summaries of any document.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
        <a href="/quiz" class="tool-card tc-green" style="text-decoration:none;">
          <div class="tool-card-icon">&#10067;</div>
          <h4>Quizzes</h4>
          <p>Auto-generated MCQs with explanations and scoring.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
        <a href="/flashcards" class="tool-card tc-amber" style="text-decoration:none;">
          <div class="tool-card-icon">&#127183;</div>
          <h4>Flashcards</h4>
          <p>Flip-card study decks from your document content.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
        <a href="/insights" class="tool-card tc-sky" style="text-decoration:none;">
          <div class="tool-card-icon">&#129504;</div>
          <h4>AI Insights</h4>
          <p>Key entities, topics, sentiment and important facts.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
        <a href="/chatbot" class="tool-card tc-pink" style="text-decoration:none;">
          <div class="tool-card-icon">&#128172;</div>
          <h4>AI Chatbot</h4>
          <p>Chat with your document and get instant answers.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
        <a href="/compare" class="tool-card tc-red" style="text-decoration:none;">
          <div class="tool-card-icon">&#128250;</div>
          <h4>Compare Docs</h4>
          <p>Side-by-side AI comparison of two documents.</p>
          <div class="tool-card-arrow">&#8594;</div>
        </a>
      </div>

      <!-- BOTTOM TWO-COLUMN -->
      <div class="bottom-grid">

        <!-- Recent Activity -->
        <div class="bottom-card">
          <div class="bottom-card-header">
            <div class="bottom-card-title">&#128336; Recent Activity</div>
            <a href="/history" class="bottom-card-link">View all &rarr;</a>
          </div>
          {% if session.pdf_filename %}
          <div class="activity-item">
            <div class="activity-icon">&#128196;</div>
            <div class="activity-info">
              <div class="activity-name">{{ session.pdf_filename }}</div>
              <div class="activity-time">Last uploaded document</div>
            </div>
          </div>
          {% else %}
          <div class="activity-empty">No documents uploaded yet.<br>Upload one to get started!</div>
          {% endif %}
        </div>

        <!-- Momentum Card -->
        <div class="bottom-card">
          <div class="bottom-card-header">
            <div class="bottom-card-title">&#128293; Keep the momentum going!</div>
          </div>
          <div class="momentum-body">
            <div class="momentum-steps">
              <div class="momentum-step {% if session.pdf_filename %}done{% endif %}">
                <div class="step-check">{% if session.pdf_filename %}&#10003;{% endif %}</div>
                Upload a document
              </div>
              <div class="momentum-step {% if session.text %}done{% endif %}">
                <div class="step-check">{% if session.text %}&#10003;{% endif %}</div>
                Generate audio
              </div>
              <div class="momentum-step">
                <div class="step-check"></div>
                Read the AI summary
              </div>
              <div class="momentum-step">
                <div class="step-check"></div>
                Take a quiz
              </div>
              <div class="momentum-step">
                <div class="step-check"></div>
                Review flashcards
              </div>
            </div>
            <div class="momentum-illus">
              <svg width="70" height="80" viewBox="0 0 70 80" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="10" y="55" width="50" height="10" rx="4" fill="#6366f1" opacity="0.2"/>
                <rect x="14" y="43" width="42" height="12" rx="4" fill="#6366f1" opacity="0.3"/>
                <rect x="18" y="31" width="34" height="12" rx="4" fill="#6366f1" opacity="0.4"/>
                <rect x="22" y="19" width="26" height="12" rx="4" fill="#8b5cf6" opacity="0.5"/>
                <rect x="26" y="7" width="18" height="12" rx="4" fill="#6366f1" opacity="0.6"/>
                <circle cx="35" cy="4" r="4" fill="#6366f1" opacity="0.7">
                  <animate attributeName="cy" values="4;2;4" dur="2s" repeatCount="indefinite"/>
                </circle>
              </svg>
            </div>
          </div>
        </div>

      </div>

    </main>

    <!-- FOOTER BAR -->
    <footer class="footer-bar">
      &#8220;The beautiful thing about learning is that no one can take it away from you.&#8221; &mdash; B.B. King
    </footer>

  </div><!-- end main-wrapper -->
</div><!-- end app-shell -->

<script>
function toggleTheme() {
  var n = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", n);
  localStorage.setItem("theme", n);
  var icon = n === "dark" ? "&#9728;" : "&#9790;";
  document.querySelectorAll("#themeBtn, .topnav-btn[onclick*='toggleTheme']").forEach(function(b) {
    b.innerHTML = icon;
  });
}
(function() {
  var s = localStorage.getItem("theme") || "light";
  document.documentElement.setAttribute("data-theme", s);
  var icon = s === "dark" ? "&#9728;" : "&#9790;";
  document.querySelectorAll("#themeBtn, .topnav-btn[onclick*='toggleTheme']").forEach(function(b) {
    b.innerHTML = icon;
  });
})();

function handleFileSelect(input) {
  if (input.files && input.files[0]) {
    showLangModal();
  }
}

function showLangModal() {
  var lang = prompt("Select language for audio:\\nEnglish, Hindi, Telugu, Tamil, French, German, Spanish, Japanese, Korean, Chinese", "English");
  if (lang) {
    var sel = document.getElementById("langSelect");
    for (var i = 0; i < sel.options.length; i++) {
      if (sel.options[i].value.toLowerCase() === lang.trim().toLowerCase()) {
        sel.selectedIndex = i;
        break;
      }
    }
  }
  startProcessing();
  document.getElementById("uploadForm").submit();
}

function startProcessing() {
  var overlay = document.getElementById("processing");
  overlay.classList.add("show");
  var fill = document.getElementById("procFill");
  var text = document.getElementById("procText");
  var steps = [
    [10, "Uploading document..."],
    [30, "Extracting text..."],
    [55, "Translating content..."],
    [75, "Generating audio..."],
    [90, "Finalizing..."]
  ];
  var i = 0;
  function next() {
    if (i < steps.length) {
      fill.style.width = steps[i][0] + "%";
      text.textContent = steps[i][1];
      i++;
      setTimeout(next, 1800);
    }
  }
  next();
}
</script>
</body>
</html>""")

with open("pdf-audio-project/templates/index.html", "w", encoding="utf-8") as f:
    f.write("".join(html_parts))
print("index.html written successfully!")
