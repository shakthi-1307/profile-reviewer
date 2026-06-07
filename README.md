                    I'M STILL WORKING ON THIS PROJECT

# 🔍 Profile Reviewer

A full-stack application that analyzes GitHub, LeetCode, and LinkedIn profiles using AI insights powered by Claude. Get comprehensive analysis of your strengths, weaknesses, experience level, and recruiter verdicts.

## ✨ Features

- **GitHub Profiles**: Analyze repositories, languages, activity, followers, and coding expertise
- **LeetCode Profiles**: Track problem-solving stats, badges, ranking, and DSA skills
- **LinkedIn Profiles**: Parse profile PDFs to extract experience, education, skills, and certifications
- **AI Analysis**: Claude AI provides insights on strengths, weaknesses, experience level, and recruiter perspective
- **Beautiful UI**: Dark-themed, responsive interface with platform-specific colors
- **Server-Side Security**: All API keys stay on the backend—never exposed to the browser

## 📋 Architecture

```
Frontend (React + Vite)        Backend (FastAPI)           External APIs
─────────────────────          ─────────────────           ──────────────
InputBar ──────────────────┐
                          │
Detect Platform           │   GET /analyze/github
Extract Username          ├─→ GET /analyze/leetcode ───→ GitHub REST API
                          │   GET /analyze/linkedin      LeetCode GraphQL
Hooks (useAnalyze) ──┐    │
                     │    ├─→ Claude API Analysis
API Client ──────────┼────┘
(fetch to FastAPI)   │
                     └──→ Process Data → Return to React

React Components Display Results
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- npm or yarn
- Anthropic API Key ([get one](https://console.anthropic.com))
- GitHub Token (optional, for higher rate limits)

### Setup Backend

1. **Navigate to backend directory**

   ```bash
   cd backend
   ```

2. **Create virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   ```bash
   # Edit .env file
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   GITHUB_TOKEN=your_github_token_here  # Optional
   ```

5. **Run the server**

   ```bash
   python run.py
   # Or with uvicorn directly:
   uvicorn app.main:app --reload --host localhost --port 8000
   ```

   Server will be available at `http://localhost:8000`

### Setup Frontend

1. **Navigate to frontend directory**

   ```bash
   cd frontend
   ```

2. **Install dependencies**

   ```bash
   npm install
   ```

3. **Configure environment (optional)**

   ```bash
   # Edit .env file (defaults to localhost:8000)
   VITE_API_URL=http://localhost:8000
   ```

4. **Run development server**

   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:5173`

5. **Build for production**
   ```bash
   npm run build
   ```

## 📁 Project Structure

```
profile-reviewer/
│
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app
│   │   ├── routes/
│   │   │   ├── github.py
│   │   │   ├── leetcode.py
│   │   │   └── linkedin.py
│   │   ├── fetchers/
│   │   │   ├── github.py           # GitHub API calls
│   │   │   ├── leetcode.py         # LeetCode GraphQL
│   │   │   └── linkedin.py         # PDF parsing
│   │   ├── ai/
│   │   │   └── analyze.py          # Claude API integration
│   │   ├── models/
│   │   │   ├── github.py
│   │   │   ├── leetcode.py
│   │   │   └── linkedin.py
│   │   └── utils/
│   │       ├── detect_platform.py
│   │       └── extract_username.py
│   ├── requirements.txt
│   ├── .env                        # Environment variables
│   └── run.py                      # Entry point
│
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   └── client.js           # Backend API calls
│   │   ├── components/
│   │   │   ├── InputBar.jsx
│   │   │   ├── Loader.jsx
│   │   │   ├── ErrorCard.jsx
│   │   │   ├── github/
│   │   │   │   ├── GitHubView.jsx
│   │   │   │   ├── RepoCard.jsx
│   │   │   │   ├── LangChart.jsx
│   │   │   │   └── ActivityBar.jsx
│   │   │   ├── leetcode/
│   │   │   │   ├── LeetCodeView.jsx
│   │   │   │   ├── ProblemStats.jsx
│   │   │   │   └── BadgeRow.jsx
│   │   │   ├── linkedin/
│   │   │   │   ├── LinkedInView.jsx
│   │   │   │   └── PdfUploader.jsx
│   │   │   └── shared/
│   │   │       ├── StatCard.jsx
│   │   │       ├── Badge.jsx
│   │   │       ├── StrengthPanel.jsx
│   │   │       └── WeakPanel.jsx
│   │   ├── hooks/
│   │   │   └── useAnalyze.js
│   │   ├── utils/
│   │   │   ├── detectPlatform.js
│   │   │   └── formatters.js
│   │   ├── constants/
│   │   │   └── platforms.js
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── .env
│
└── README.md
```

## 🔌 API Endpoints

### GitHub Analysis

```bash
POST /analyze/github
Content-Type: application/json

{
  "username": "torvalds"
}
```

**Response:**

```json
{
  "username": "torvalds",
  "platform": "github",
  "user": {
    /* user data */
  },
  "repositories": [
    /* repos */
  ],
  "days_active": 5000,
  "primary_languages": { "C": 50, "Python": 30 },
  "total_stars": 180000,
  "total_forks": 45000,
  "analysis": {
    "summary": "...",
    "strong_sides": ["..."],
    "weak_sides": ["..."],
    "experience_level": "Expert",
    "recruiter_verdict": "..."
  }
}
```

### LeetCode Analysis

```bash
POST /analyze/leetcode
Content-Type: application/json

{
  "username": "username"
}
```

### LinkedIn Analysis

```bash
POST /analyze/linkedin
Content-Type: application/json

{
  "profile_data": "base64_encoded_pdf"
}
```

## 🔑 Environment Variables

### Backend (.env)

```
ANTHROPIC_API_KEY=sk-ant-...
GITHUB_TOKEN=ghp_...  # Optional
BACKEND_HOST=localhost
BACKEND_PORT=8000
```

### Frontend (.env)

```
VITE_API_URL=http://localhost:8000
```

## 🛠️ Technology Stack

### Backend

- **Framework**: FastAPI
- **Language**: Python
- **AI**: Anthropic Claude
- **HTTP Client**: httpx
- **PDF Parsing**: pdfplumber
- **Data Validation**: Pydantic
- **Server**: Uvicorn

### Frontend

- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: CSS3
- **HTTP Client**: Fetch API

## 💡 How It Works

1. **User Input**: Enter a GitHub URL, LeetCode handle, or LinkedIn profile
2. **Platform Detection**: Frontend detects which platform (server-side validated)
3. **Data Fetching**: Backend calls respective APIs securely
4. **AI Analysis**: Claude analyzes the data and generates insights
5. **Display**: React renders the results with platform-specific styling

## 🚦 Current Limitations

- LinkedIn requires PDF upload (API access restricted)
- Rate limits apply to public APIs
- LeetCode GraphQL has limited fields
- PDF parsing is basic (text extraction only)

## 🔐 Security

- All API keys are stored on the backend only
- Frontend never has direct access to external APIs
- Environment variables are not exposed to the browser
- CORS is configured for local development (adjust for production)

## 📝 Example Analysis

**GitHub Profile Analysis:**

```
Summary: Linus Torvalds is the creator of the Linux kernel, demonstrating exceptional systems programming expertise and massive open-source impact.

Experience Level: Expert

Strong Sides:
- Exceptional systems programming
- Massive open source impact
- Long-term project maintenance

Areas to Improve:
- Limited web/frontend presence
- Few pinned modern projects

Recruiter Verdict: One of the most impactful engineers in computing history.
```

## 🐛 Troubleshooting

### Backend Issues

**"Connection refused" error**

- Make sure backend is running: `python run.py`
- Check if port 8000 is available

**"ANTHROPIC_API_KEY not found"**

- Add key to `.env` file in backend directory
- Restart the server

**GitHub rate limit exceeded**

- Add a GitHub token to `.env`: `GITHUB_TOKEN=your_token`

### Frontend Issues

**"Cannot fetch from API"**

- Make sure backend is running
- Check `VITE_API_URL` in `.env`
- Verify CORS is enabled in FastAPI

**"Platform not detected"**

- Make sure the input is a valid URL or username
- Try with just the username (e.g., "torvalds")

## 🤝 Contributing

This is a personal project. Feel free to fork and modify!

## 📄 License

MIT License - feel free to use and modify

## 🙏 Acknowledgments

- Claude AI (Anthropic) for analysis
- GitHub, LeetCode, and LinkedIn APIs
- React and FastAPI communities

## 📧 Questions?

If you have questions about the project, feel free to open an issue or check the README again!

---

**Start analyzing profiles now**: Open `http://localhost:5173` in your browser (after starting both servers)
