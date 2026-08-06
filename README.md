# ⚡ YouTube AI Comment Triage & Sponsor Alert Bot

> **Automated Creator Community Management powered by Groq LPU Speed and YouTube Data API v3.**

---

## 🎯 The Problem

As a YouTube channel grows, managing the comment section becomes a major operational bottleneck:
* **Lost Revenue:** High-value brand deals, sponsorship inquiries, and collaboration offers get buried beneath thousands of casual comments, emoji spam, and self-promotions.
* **Missed Feedback:** Urgent video issues (e.g., *"audio cuts out at 3:12"* or broken links) go unnoticed during the critical first few hours after an upload.
* **Time Drain:** Creators and community managers spend hours scrolling through repetitive comments just to write basic replies.

---

## 🚀 The Solution

The **YouTube AI Comment Triage Bot** connects the **YouTube Data API v3** with **Groq's Llama 3.3 (70B)** model to fetch, analyze, classify, and summarize hundreds of comments in sub-second speeds.

### ✨ Key Features
* **⚡ Sub-Second Intent Classification:** Automatically categorizes comments into `SPONSOR_INQUIRY`, `BUG_REPORT`, `CONTENT_IDEA`, `GENERAL`, or `SPAM`.
* **🚨 Priority Flagging:** Automatically tags potential brand deals and critical technical feedback as **HIGH PRIORITY**.
* **💬 AI Draft Replies:** Generates natural, ready-to-use draft responses for genuine comments to accelerate community engagement.
* **📥 One-Click CSV Export:** Download triaged reports directly as a CSV file for team review or CRM integration.
  
[![YouTube AI Comment Triage Bot Demo](https://img.youtube.com/vi/zWlq5NTGeiE/maxresdefault.jpg)](https://www.youtube.com/watch?v=zWlq5NTGeiE)
---
## 🛠️ Quickstart & Local Setup

### 1. Prerequisites
* **Python 3.9+**
* **Groq API Key** (Free from [Groq Console](https://console.groq.com/))
* **YouTube Data API v3 Key** (Free from [Google Cloud Console](https://console.cloud.google.com/))

### 2. Installation

Clone the repository and install dependencies:

git clone [https://github.com/namanyawalkar2006/Youtube-Automation.git](https://github.com/namanyawalkar2006/Youtube-Automation.git)
cd Youtube-Automation
pip install -r requirements.txt

### 3. Environment Setup
Create a .env file in the project root directory:

Code snippet
YOUTUBE_API_KEY="your_youtube_api_key_here"
GROQ_API_KEY="your_groq_api_key_here"

### 4. Launch the Application
Bash
streamlit run app.py

### 📸 How to Use
Open http://localhost:8501 in your browser.

Enter any active YouTube Video ID or full video URL.

Click Analyze Comments.

View categorized sponsor alerts, generated reply drafts, and export your report via CSV.

### 👤 Author
Naman K Yawalkar — Full-Stack Development, API Integration, and Prompt Engineering

GitHub: @namanyawalkar2006
