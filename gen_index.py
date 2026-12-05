BODY = """
<div class="app-shell">

<!-- SIDEBAR -->
<aside class="sidebar">
  <div class="sidebar-logo">
    <div class="sidebar-logo-icon">&#9733;</div>
    <div class="sidebar-logo-text">Smart<span>Doc AI</span></div>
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
    <div class="ai-card-icon">&#127891;</div>
    <div class="ai-card-title">Study better with AI</div>
    <div class="ai-card-sub">Upload a doc and let AI do the heavy lifting.</div>
    <a href="#" class="ai-card-link" onclick="document.getElementById('fileInput').click();return false;">Get started &#8594;</a>
  </div>
  <div class="sidebar-bottom">
    <button class="sidebar-bottom-btn" id="themeBtn" onclick="toggleTheme()" title="Toggle theme">&#9728;</button>
    <button class="sidebar-bottom-btn" title="Notifications">&#128276;</button>
    <button class="sidebar-bottom-btn" title="Help">&#63;</button>
  </div>
</aside>

<!-- MAIN WRAPPER -->
<div class="main-wrapper">

  <!-- TOP NAVBAR -->
  <header class="topnav">
    <div class="topnav-brand">
      <div style="width:28px;height:28px;border-radius:7px;background:linear-gradient(135deg,#5b5ef4,#8b5cf6);display:flex;align-items:center;justify-content:center;font-size:12px;color:white;">&#9733;</div>
      <span style="font-size:15px;font-weight:800;color:var(--text);letter-spacing:-0.3px;">SmartDoc <span style="color:var(--accent);">AI</span></span>
    </div>
    <div class="topnav-search">
      <span class="topnav-search-icon">&#128269;</span>
      <input type="text" placeholder="Search your documents or ask AI..." />
      <span class="topnav-search-kbd">&#8984;K</span>
    </div>
    <div class="topnav-right">
      <button class="topnav-btn" onclick="toggleTheme()" title="Toggle theme">&#9728;</button>
      <button class="topnav-btn" title="Notifications" style="position:relative;">
        &#128276;
        <span class="notif-dot"></span>
      </button>
      <div class="topnav-user">
        <div class="topnav-avatar">{{ (session.user or 'hi')[0]|upper }}</div>
        <span>Hi, {{ session.user or 'hi' }}</span>
        <span class="topnav-chevron">&#9660;</span>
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

    <!-- HERO SECTION -->
    <div class="hero-section">
      <div class="hero-left">
        <div class="hero-greeting">Welcome back, {{ session.user or 'hi' }}! &#128075;</div>
        <div class="hero-title">Study Smarter,</div>
        <div class="hero-title-purple">Not Harder.</div>
        <div class="hero-subtitle">Transform your PDFs into interactive learning experiences with the power of AI.</div>
        <button class="hero-upload-btn" id="uploadBtn" onclick="openLangModal()">
          <span>&#128196;</span>
          Upload a Document / PDF, DOCX, TXT and more
        </button>
      </div>
      <div class="hero-right">
        <svg class="hero-illus-svg" viewBox="0 0 300 230" fill="none" xmlns="http://www.w3.org/2000/svg">
          <!-- Background glow -->
          <ellipse cx="200" cy="160" rx="90" ry="50" fill="#5b5ef4" opacity="0.06"/>
          <!-- Desk surface -->
          <rect x="30" y="168" width="240" height="10" rx="5" fill="#e8eaf6"/>
          <rect x="30" y="174" width="240" height="4" rx="2" fill="#c5cae9"/>
          <!-- Desk lamp pole -->
          <rect x="228" y="100" width="5" height="70" rx="2.5" fill="#7c83e8"/>
          <!-- Desk lamp arm -->
          <path d="M230 100 Q240 80 255 75" stroke="#7c83e8" stroke-width="4" stroke-linecap="round" fill="none"/>
          <!-- Lamp shade -->
          <ellipse cx="255" cy="72" rx="18" ry="10" fill="#fbbf24" opacity="0.9"/>
          <path d="M237 72 Q255 85 273 72" fill="#f59e0b" opacity="0.7"/>
          <!-- Lamp glow -->
          <ellipse cx="255" cy="90" rx="30" ry="20" fill="#fbbf24" opacity="0.08"/>
          <!-- Laptop base -->
          <rect x="95" y="138" width="130" height="30" rx="8" fill="#6366f1" opacity="0.3"/>
          <rect x="100" y="140" width="120" height="26" rx="6" fill="#818cf8" opacity="0.4"/>
          <!-- Laptop hinge -->
          <rect x="148" y="136" width="24" height="5" rx="2.5" fill="#6366f1" opacity="0.5"/>
          <!-- Laptop screen outer -->
          <rect x="98" y="72" width="124" height="68" rx="8" fill="#4f46e5" opacity="0.35"/>
          <!-- Laptop screen inner (glowing) -->
          <rect x="104" y="78" width="112" height="56" rx="5" fill="#eef2ff"/>
          <!-- Screen content - header bar -->
          <rect x="108" y="82" width="104" height="8" rx="3" fill="#5b5ef4" opacity="0.7"/>
          <!-- Screen content - text lines -->
          <rect x="108" y="95" width="80" height="4" rx="2" fill="#6366f1" opacity="0.4"/>
          <rect x="108" y="103" width="96" height="3" rx="1.5" fill="#6366f1" opacity="0.25"/>
          <rect x="108" y="110" width="70" height="3" rx="1.5" fill="#6366f1" opacity="0.2"/>
          <rect x="108" y="117" width="55" height="3" rx="1.5" fill="#6366f1" opacity="0.15"/>
          <!-- Screen glow -->
          <rect x="104" y="78" width="112" height="56" rx="5" fill="url(#screenGlow)" opacity="0.3"/>
          <!-- Woman body -->
          <ellipse cx="62" cy="158" rx="26" ry="16" fill="#8b5cf6" opacity="0.25"/>
          <!-- Woman torso -->
          <rect x="48" y="128" width="28" height="32" rx="10" fill="#7c3aed" opacity="0.35"/>
          <!-- Woman head -->
          <circle cx="62" cy="118" r="20" fill="#fde68a" opacity="0.9"/>
          <!-- Hair -->
          <ellipse cx="62" cy="104" rx="20" ry="10" fill="#1e1b4b"/>
          <rect x="42" y="104" width="8" height="28" rx="4" fill="#1e1b4b"/>
          <rect x="72" y="104" width="8" height="28" rx="4" fill="#1e1b4b"/>
          <!-- Face features -->
          <circle cx="56" cy="117" r="2.5" fill="#1e1b4b" opacity="0.8"/>
          <circle cx="68" cy="117" r="2.5" fill="#1e1b4b" opacity="0.8"/>
          <path d="M57 125 Q62 129 67 125" stroke="#e11d48" stroke-width="1.5" stroke-linecap="round" fill="none"/>
          <!-- Arm reaching to laptop -->
          <path d="M75 140 Q90 145 100 148" stroke="#fde68a" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.8"/>
          <!-- Book stack (right side) -->
          <rect x="240" y="148" width="38" height="10" rx="3" fill="#5b5ef4" opacity="0.7"/>
          <rect x="243" y="138" width="32" height="10" rx="3" fill="#fbbf24" opacity="0.8"/>
          <rect x="246" y="128" width="26" height="10" rx="3" fill="#ef4444" opacity="0.7"/>
          <rect x="249" y="118" width="20" height="10" rx="3" fill="#8b5cf6" opacity="0.7"/>
          <!-- Book spines detail -->
          <line x1="244" y1="148" x2="244" y2="158" stroke="white" stroke-width="1" opacity="0.4"/>
          <line x1="247" y1="138" x2="247" y2="148" stroke="white" stroke-width="1" opacity="0.4"/>
          <!-- Coffee mug -->
          <rect x="195" y="152" width="22" height="18" rx="4" fill="#e0e7ff"/>
          <path d="M217 158 Q224 158 224 163 Q224 168 217 168" stroke="#6366f1" stroke-width="2.5" fill="none" stroke-linecap="round"/>
          <rect x="198" y="155" width="16" height="3" rx="1.5" fill="#6366f1" opacity="0.4"/>
          <!-- Steam from mug -->
          <path d="M202 150 Q204 145 202 140" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" fill="none" opacity="0.5"/>
          <path d="M208 150 Q210 144 208 138" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" fill="none" opacity="0.5"/>
          <!-- Plant pot -->
          <rect x="30" y="148" width="28" height="22" rx="4" fill="#7c3aed" opacity="0.5"/>
          <rect x="27" y="165" width="34" height="5" rx="2.5" fill="#6d28d9" opacity="0.6"/>
          <!-- Plant leaves -->
          <ellipse cx="44" cy="138" rx="12" ry="20" fill="#16a34a" opacity="0.7" transform="rotate(-20 44 138)"/>
          <ellipse cx="44" cy="138" rx="12" ry="20" fill="#15803d" opacity="0.6" transform="rotate(20 44 138)"/>
          <ellipse cx="44" cy="130" rx="8" ry="16" fill="#22c55e" opacity="0.6" transform="rotate(0 44 130)"/>
          <!-- Floating sparkles/stars -->
          <circle cx="175" cy="55" r="3" fill="#5b5ef4" opacity="0.7">
            <animate attributeName="opacity" values="0.7;0.1;0.7" dur="2s" repeatCount="indefinite"/>
            <animate attributeName="r" values="3;4;3" dur="2s" repeatCount="indefinite"/>
          </circle>
          <circle cx="270" cy="45" r="2" fill="#8b5cf6" opacity="0.6">
            <animate attributeName="opacity" values="0.6;0.1;0.6" dur="2.5s" repeatCount="indefinite"/>
          </circle>
          <circle cx="140" cy="40" r="2.5" fill="#5b5ef4" opacity="0.5">
            <animate attributeName="opacity" values="0.5;0.1;0.5" dur="3s" repeatCount="indefinite"/>
          </circle>
          <circle cx="285" cy="100" r="2" fill="#fbbf24" opacity="0.6">
            <animate attributeName="opacity" values="0.6;0.2;0.6" dur="1.8s" repeatCount="indefinite"/>
          </circle>
          <!-- Star decorations -->
          <text x="155" y="35" font-size="10" fill="#5b5ef4" opacity="0.5">&#10022;</text>
          <text x="280" y="60" font-size="8" fill="#8b5cf6" opacity="0.4">&#10022;</text>
          <text x="120" y="55" font-size="6" fill="#5b5ef4" opacity="0.35">&#10022;</text>
          <!-- Gradient def -->
          <defs>
            <radialGradient id="screenGlow" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="#5b5ef4" stop-opacity="0.3"/>
              <stop offset="100%" stop-color="#5b5ef4" stop-opacity="0"/>
            </radialGradient>
          </defs>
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

    <!-- LANGUAGE SELECTION MODAL -->
    <div class="lang-modal" id="langModal">
      <div class="lang-modal-card">
        <h3>&#128196; Upload Document</h3>
        <p>Choose the output language for audio generation, then select your file.</p>
        <select class="lang-select" id="modalLangSelect">
          <option value="English">&#127482;&#127480; English</option>
          <option value="Hindi">&#127470;&#127475; Hindi</option>
          <option value="Telugu">&#127470;&#127475; Telugu</option>
          <option value="Tamil">&#127470;&#127475; Tamil</option>
          <option value="French">&#127467;&#127479; French</option>
          <option value="German">&#127465;&#127466; German</option>
          <option value="Spanish">&#127466;&#127480; Spanish</option>
          <option value="Japanese">&#127471;&#127477; Japanese</option>
          <option value="Korean">&#127472;&#127479; Korean</option>
          <option value="Chinese">&#127464;&#127475; Chinese</option>
        </select>
        <div class="lang-modal-btns">
          <button class="lang-modal-cancel" onclick="closeLangModal()">Cancel</button>
          <button class="lang-modal-submit" onclick="proceedUpload()">&#128196; Choose File &amp; Upload</button>
        </div>
      </div>
    </div>

    <!-- PROCESSING OVERLAY -->
    <div id="processing">
      <div class="proc-card">
        <div class="proc-spinner"></div>
        <h3>Processing your document</h3>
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
    <div class="tools-grid">
      <a href="/summary" class="tool-card tc-purple" style="text-decoration:none;">
        <div class="tool-card-icon">&#11088;</div>
        <h4>AI Summaries</h4>
        <p>Instant simple or detailed summaries of any document.</p>
        <div class="tool-card-arrow">&#8594;</div>
      </a>
      <a href="/quiz" class="tool-card tc-yellow" style="text-decoration:none;">
        <div class="tool-card-icon">&#10067;</div>
        <h4>Quizzes</h4>
        <p>Auto-generated MCQs with explanations and scoring.</p>
        <div class="tool-card-arrow">&#8594;</div>
      </a>
      <a href="/flashcards" class="tool-card tc-blue" style="text-decoration:none;">
        <div class="tool-card-icon">&#128202;</div>
        <h4>Flashcards</h4>
        <p>Flip-card study decks from your document content.</p>
        <div class="tool-card-arrow">&#8594;</div>
      </a>
      <a href="/insights" class="tool-card tc-red" style="text-decoration:none;">
        <div class="tool-card-icon">&#128200;</div>
        <h4>AI Insights</h4>
        <p>Key entities, topics, sentiment and important facts.</p>
        <div class="tool-card-arrow">&#8594;</div>
      </a>
      <a href="/chatbot" class="tool-card tc-cyan" style="text-decoration:none;">
        <div class="tool-card-icon">&#128172;</div>
        <h4>AI Chatbot</h4>
        <p>Chat with your document and get instant answers.</p>
        <div class="tool-card-arrow">&#8594;</div>
      </a>
      <a href="/compare" class="tool-card tc-green" style="text-decoration:none;">
        <div class="tool-card-icon">&#9783;</div>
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
          <a href="/history" class="bottom-card-link">View all &#8594;</a>
        </div>
        {% if session.pdf_filename %}
        <div class="activity-item">
          <div class="activity-icon">&#128196;</div>
          <div class="activity-info">
            <div class="activity-name">{{ session.pdf_filename }}</div>
            <div class="activity-meta">Summary generated &bull; 2 mins ago</div>
          </div>
          <div class="activity-right">
            <span class="activity-badge">&#10003; Completed</span>
            <span class="activity-menu">&#8942;</span>
          </div>
        </div>
        {% else %}
        <div class="activity-empty">
          &#128196; No documents uploaded yet.<br>Upload one to get started!
        </div>
        {% endif %}
      </div>

      <!-- Momentum Card -->
      <div class="bottom-card">
        <div class="bottom-card-header">
          <div>
            <div class="bottom-card-title">Keep the momentum going! &#128170;</div>
            <div class="bottom-card-subtitle">Small steps today, big results tomorrow.</div>
          </div>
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
          </div>
          <div class="momentum-illus">
            <svg width="90" height="100" viewBox="0 0 90 100" fill="none" xmlns="http://www.w3.org/2000/svg">
              <!-- Books stack -->
              <rect x="10" y="68" width="60" height="12" rx="4" fill="#5b5ef4" opacity="0.25"/>
              <rect x="14" y="55" width="52" height="13" rx="4" fill="#5b5ef4" opacity="0.35"/>
              <rect x="18" y="42" width="44" height="13" rx="4" fill="#8b5cf6" opacity="0.45"/>
              <rect x="22" y="29" width="36" height="13" rx="4" fill="#fbbf24" opacity="0.6"/>
              <rect x="26" y="16" width="28" height="13" rx="4" fill="#5b5ef4" opacity="0.65"/>
              <!-- Plant -->
              <rect x="62" y="72" width="18" height="10" rx="3" fill="#7c3aed" opacity="0.5"/>
              <ellipse cx="71" cy="65" rx="8" ry="12" fill="#16a34a" opacity="0.7" transform="rotate(-15 71 65)"/>
              <ellipse cx="71" cy="65" rx="8" ry="12" fill="#22c55e" opacity="0.6" transform="rotate(15 71 65)"/>
              <!-- Coffee mug -->
              <rect x="5" y="72" width="16" height="12" rx="3" fill="#e0e7ff"/>
              <path d="M21 76 Q26 76 26 79 Q26 82 21 82" stroke="#6366f1" stroke-width="2" fill="none" stroke-linecap="round"/>
              <!-- Star -->
              <text x="38" y="12" font-size="10" fill="#5b5ef4" opacity="0.6">&#10022;</text>
            </svg>
          </div>
        </div>
      </div>

    </div>

  </main>

  <!-- FOOTER -->
  <footer class="footer-bar">
    &#9733; &ldquo;The beautiful thing about learning is that no one can take it away from you.&rdquo;
  </footer>

</div><!-- end main-wrapper -->
</div><!-- end app-shell -->

<script>
function toggleTheme() {
  var html = document.documentElement;
  var current = html.getAttribute('data-theme');
  var next = current === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  localStorage.setItem('theme', next);
  var btn = document.getElementById('themeBtn');
  if (btn) btn.textContent = next === 'dark' ? '\\u263D' : '\\u2600';
}

// Initialize theme button icon
(function(){
  var t = localStorage.getItem('theme') || 'light';
  var btn = document.getElementById('themeBtn');
  if (btn) btn.textContent = t === 'dark' ? '\\u263D' : '\\u2600';
})();

function openLangModal() {
  document.getElementById('langModal').classList.add('show');
}

function closeLangModal() {
  document.getElementById('langModal').classList.remove('show');
}

function proceedUpload() {
  var sel = document.getElementById('modalLangSelect').value;
  document.getElementById('langSelect').value = sel;
  closeLangModal();
  document.getElementById('fileInput').click();
}

function handleFileSelect(input) {
  if (input.files && input.files[0]) {
    document.getElementById('processing').classList.add('show');
    animateProgress();
    document.getElementById('uploadForm').submit();
  }
}

function animateProgress() {
  var fill = document.getElementById('procFill');
  var text = document.getElementById('procText');
  var steps = [
    [15, 'Uploading file...'],
    [35, 'Extracting text...'],
    [55, 'Translating content...'],
    [75, 'Generating audio...'],
    [90, 'Almost done...'],
    [100, 'Finalizing...']
  ];
  var i = 0;
  function next() {
    if (i < steps.length) {
      fill.style.width = steps[i][0] + '%';
      text.textContent = steps[i][1];
      i++;
      setTimeout(next, 1800);
    }
  }
  next();
}

// Close modal on backdrop click
document.getElementById('langModal').addEventListener('click', function(e) {
  if (e.target === this) closeLangModal();
});
</script>
</body>
</html>"""

with open('pdf-audio-project/templates/index.html', 'a', encoding='utf-8') as f:
    f.write(BODY)

total = len(open('pdf-audio-project/templates/index.html', encoding='utf-8').read())
print('Total file length:', total)
