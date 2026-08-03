import os
import json
import streamlit as st
from googleapiclient.discovery import build
from groq import Groq
from dotenv import load_dotenv
from dotenv import load_dotenv
import os

load_dotenv()

# Debug check in terminal
print("YouTube Key Loaded:", bool(os.getenv("YOUTUBE_API_KEY")))
print("Groq Key Loaded:", bool(os.getenv("GROQ_API_KEY")))

load_dotenv(dotenv_path=".envfile")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="Lightning Comment Triage", page_icon="⚡", layout="wide")
st.title("⚡ YouTube AI Comment Triage & Sponsor Alert")
st.caption("Powered by Groq LPU Speed & YouTube Data API v3")

video_url_or_id = st.text_input("Enter YouTube Video ID (e.g., dQw4w9WgXcQ):", "dQw4w9WgXcQ")

def extract_video_id(url_or_id):
    if "v=" in url_or_id:
        return url_or_id.split("v=")[1].split("&")[0]
    return url_or_id

if st.button("Analyze Comments", type="primary"):
    if not YOUTUBE_API_KEY or not GROQ_API_KEY:
        st.error("Missing API keys! Ensure YOUTUBE_API_KEY and GROQ_API_KEY are in your .env file.")
    else:
        video_id = extract_video_id(video_url_or_id)
        
        with st.spinner("Fetching comments from YouTube API..."):
            try:
                youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
                request = youtube.commentThreads().list(
                    part="snippet",
                    videoId=video_id,
                    maxResults=25,
                    textFormat="plainText"
                )
                response = request.execute()
                
                comments = [
                    {
                        "id": item["id"],
                        "author": item["snippet"]["topLevelComment"]["snippet"]["authorDisplayName"],
                        "text": item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
                    }
                    for item in response.get("items", [])
                ]
            except Exception as e:
                st.error(f"Error fetching comments: {e}")
                st.stop()

        with st.spinner("Analyzing with Groq (Llama 3.3)..."):
            groq_client = Groq(api_key=GROQ_API_KEY)
            
            prompt = f"""
            You are an AI community assistant for a YouTube channel.
            Analyze these comments and classify each into:
            - category: ["SPONSOR_INQUIRY", "BUG_REPORT", "CONTENT_IDEA", "GENERAL", "SPAM"]
            - priority: ["HIGH", "MEDIUM", "LOW"]
            - suggested_reply: A friendly, short draft reply (or null if SPAM)

            Comments:
            {json.dumps(comments, indent=2)}

            Output format MUST be a raw JSON array of objects with keys: "author", "text", "category", "priority", "suggested_reply".
            """

            chat_completion = groq_client.chat.completions.create(
                messages=[
                    {"role": "system", "content": "You are a JSON generator. Respond ONLY with a valid JSON array."},
                    {"role": "user", "content": prompt}
                ],
                model="llama-3.3-70b-versatile",
                temperature=0.1
            )
            
            try:
                analyzed_comments = json.loads(chat_completion.choices[0].message.content)
            except Exception as e:
                st.error("Failed to parse AI response as JSON.")
                st.stop()

        st.success(f"Analyzed {len(analyzed_comments)} comments in seconds!")
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("🚨 High Priority & Sponsor Inquiries")
            for c in analyzed_comments:
                if c.get("category") in ["SPONSOR_INQUIRY", "BUG_REPORT"] or c.get("priority") == "HIGH":
                    with st.expander(f"[{c.get('category')}] {c.get('author')}", expanded=True):
                        st.write(f"**Comment:** {c.get('text')}")
                        st.info(f"**Suggested Reply:** {c.get('suggested_reply')}")
                        
        with col2:
            st.subheader("💡 Content Ideas & General Comments")
            for c in analyzed_comments:
                if c.get("category") not in ["SPONSOR_INQUIRY", "BUG_REPORT"] and c.get("priority") != "HIGH":
                    with st.expander(f"[{c.get('category')}] {c.get('author')}"):
                        st.write(f"**Comment:** {c.get('text')}")
                        if c.get("suggested_reply"):
                            st.write(f"*Draft Reply:* {c.get('suggested_reply')}")
                            # Add Summary Metrics at the Top
col_a, col_b, col_c = st.columns(3)
col_a.metric("Total Comments", len(analyzed_comments))
col_b.metric("Sponsors & Feedback", sum(1 for c in analyzed_comments if c.get("category") in ["SPONSOR_INQUIRY", "BUG_REPORT"]))
col_c.metric("Content Ideas", sum(1 for c in analyzed_comments if c.get("category") == "CONTENT_IDEA"))

# Add Download Button for Exporting Results
import pandas as pd
df = pd.DataFrame(analyzed_comments)
csv = df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="📥 Download Triage Report (CSV)",
    data=csv,
    file_name="youtube_comment_triage.csv",
    mime="text/csv",
)