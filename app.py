import streamlit as st
from Src.helper import extract_text_from_pdf, ask_groq
from Src.job_api import fetch_all_jobs  

st.set_page_config(page_title="Job Recommender", layout="wide")
st.title("AI Job Recommender")
st.markdown("Upload Your Resume to get analysis and job recommendations.")

upload_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])

if upload_file:
    with st.spinner("Extracting text from resume..."):
        resume_text = extract_text_from_pdf(upload_file)

    with st.spinner("Summarizing the resume..."):
        summary = ask_groq(
            f"Summarize this resume highlighting the skills, education, and experience:\n{resume_text}", 
            max_tokens=500
        )

    with st.spinner("Finding skill gaps..."):
        gaps = ask_groq(
            f"Analyze this resume and highlight missing skills and experience needed for better opportunity:\n{resume_text}", 
            max_tokens=400
        )

    with st.spinner("Creating future roadmap..."):
        roadmap = ask_groq(
            f"Based on this resume suggest a future roadmap to improve job opportunities: "
            f"skills to learn and industry exposure:\n{resume_text}", 
            max_tokens=400
        )

    st.markdown("---")
    st.header("📌 Skill Gaps and Missing Areas")
    st.markdown(
        f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{gaps}</div>", 
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.header("🚀 Future Preparation Strategy")
    st.markdown(
        f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{roadmap}</div>", 
        unsafe_allow_html=True
    )

    st.success("✅ Resume Analysis Completed")

    if st.button("Get Job Recommendations"):
        with st.spinner("Generating job keywords..."):
            keywords = ask_groq(
                f"Based on this resume summary, suggest the best job titles and keywords for searching jobs. "
                f"Give a comma-separated list only, no explanation.\n\nSummary: {summary}",
                max_tokens=100
            )
            search_keywords = keywords.replace("\n", "").strip()

        st.success(f"🔑 Job Keywords: {search_keywords}")

        with st.spinner("Fetching jobs from APIs..."):
            jobs = fetch_all_jobs(search_keywords, location="India", rows=10)

        st.markdown("---")
        st.header("🌐 Recommended Jobs")

        all_jobs = []
        for source, job_list in jobs.items():
            for job in job_list:
                job["source"] = source
                all_jobs.append(job)

        if all_jobs:
            for job in all_jobs:
                st.markdown(f"[**{job.get('title')}** at *{job.get('company')}*]({job.get('url')})")
                st.markdown(f"📍 {job.get('location')}  |  🔗 Source: {job.get('source')}")
                st.markdown("---")
        else:
            st.warning("⚠️ No jobs found. Try a different resume or keywords.")
