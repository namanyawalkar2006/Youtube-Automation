⚡ YouTube AI Comment Triage & Sponsor Alert Bot
Automated Creator Community Management powered by Groq LPU Speed and YouTube Data API v3.

🎯 The Problem
As YouTube channels scale, comment sections quickly become unmanageable:

Lost Revenue: High-value brand deals, sponsorship inquiries, and collaboration requests get buried beneath thousands of casual comments and spam.

Missed Feedback: Urgent bug reports (e.g., "audio cuts out at 3:12") go unnoticed during the crucial first hours of a video upload.

Time Drain: Creators and community managers spend hours manually scrolling through comments to draft routine responses.

🚀 The Solution
The YouTube AI Comment Triage Bot automatically fetches top-level video comments using the YouTube Data API v3 and processes them at sub-second speeds using Groq's Llama-3.3-70b-versatile model.

Key Capabilities
Sub-Second Intent Classification: Instantly categorizes incoming comments into SPONSOR_INQUIRY, BUG_REPORT, CONTENT_IDEA, GENERAL, or SPAM.

Smart Priority Flagging: Automatically tags urgent sponsor requests and critical video issues as HIGH PRIORITY.

AI Draft Response Generation: Generates contextual, ready-to-post draft replies for non-spam comments to streamline community engagement.

One-Click CSV Export: Export triaged community reports for offline review or CRM tracking.

🏗️ Architecture & Tech Stack
┌─────────────────────────┐      ┌──────────────────────────────┐
│  YouTube Data API v3    │      │    Streamlit Dashboard       │
│  (Fetches Raw Comments) │ ───► │  (User Frontend & CSV Export)│
└─────────────────────────┘      └──────────────┬───────────────┘
                                                │
                                                ▼
                                 ┌──────────────────────────────┐
                                 │     Groq API (Llama 3.3)     │
                                 │ (Structured JSON Inference) │
                                 └──────────────────────────────┘
Frontend: Streamlit

Backend / Scripting: Python 3.10+

AI & LLM Inference: Groq API (llama-3.3-70b-versatile)

Data Sources: Google Cloud Platform — YouTube Data API v3

🛠️ Quickstart & Local Setup
1. Prerequisites
Python 3.9 or higher

Groq API Key

YouTube Data API v3 Key

2. Installation
Clone the repository and install dependencies:

Bash
git clone https://github.com/YOUR_USERNAME/youtube-comment-triage.git
cd youtube-comment-triage
pip install -r requirements.txt
3. Environment Configuration
Create a .env file in the project root directory:

Code snippet
YOUTUBE_API_KEY="your_youtube_api_key_here"
GROQ_API_KEY="your_groq_api_key_here"
4. Run the Application
Bash
streamlit run app.py
📸 Usage
Open the web interface at http://localhost:8501.

Enter any active YouTube Video ID or full URL.

Click Analyze Comments.

View real-time category counts, high-priority sponsor alerts, generated reply drafts, and export your report via CSV.

👥 Team Info
Developer: Naman K Yawalkar

Role: Full-Stack Development, API Integration, and Prompt Engineering
