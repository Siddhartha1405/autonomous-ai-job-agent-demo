import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Autonomous AI Job Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Autonomous AI Job Agent")

st.caption(
    "AI-powered career automation | "
    "Developed by Sai Siddhartha Adhimulam"
)

st.info(
    "Interactive portfolio demonstration. "
    "All job listings are synthetic. "
    "No live applications are submitted."
)

st.sidebar.header("Candidate Profile")

skills = st.sidebar.multiselect(
    "Technical Skills",
    [
        "Python", "Java", "Spring Boot", "React",
        "SQL", "Docker", "AWS", "LangChain",
        "REST APIs", "Kubernetes", "TypeScript",
        "LLM", "CI/CD"
    ],
    default=[
        "Python", "Java", "Spring Boot",
        "SQL", "Docker", "LLM", "REST APIs"
    ]
)

threshold = st.sidebar.slider(
    "Minimum Skill Match (%)", 50, 100, 70
)

jobs = [
    {
        "company": "Example AI Labs",
        "role": "Junior AI Engineer",
        "location": "Remote - US",
        "required": ["Python", "LLM", "REST APIs"]
    },
    {
        "company": "Example Cloud Systems",
        "role": "Backend Software Engineer",
        "location": "Dallas, TX",
        "required": ["Java", "Spring Boot", "SQL"]
    },
    {
        "company": "Example Data Technologies",
        "role": "Generative AI Engineer",
        "location": "Austin, TX",
        "required": ["Python", "LangChain", "LLM"]
    },
    {
        "company": "Example Digital Solutions",
        "role": "Full Stack Developer",
        "location": "Seattle, WA",
        "required": ["React", "Java", "TypeScript"]
    },
    {
        "company": "Example Infrastructure",
        "role": "DevOps Engineer",
        "location": "Remote - US",
        "required": ["Docker", "AWS", "Kubernetes", "CI/CD"]
    }
]

results = []

for job in jobs:
    required = set(job["required"])
    matched = required.intersection(skills)
    missing = required.difference(skills)

    score = round(len(matched) / len(required) * 100)

    results.append({
        "Company": job["company"],
        "Job Title": job["role"],
        "Location": job["location"],
        "Match Score": score,
        "Missing Skills": ", ".join(sorted(missing)) or "None",
        "Decision": (
            "Ready for review"
            if score >= threshold and not missing
            else "Hold"
        )
    })

df = pd.DataFrame(results).sort_values(
    "Match Score", ascending=False
)

a, b, c, d = st.columns(4)

a.metric("Sample Jobs", len(df))
b.metric("Above Threshold", int(
    (df["Match Score"] >= threshold).sum()
))
c.metric("Ready for Review", int(
    (df["Decision"] == "Ready for review").sum()
))
d.metric("Live Submissions", 0)

st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "Job Opportunities",
    "Qualification Screening",
    "System Architecture",
    "Project Results"
])

with tab1:

    search = st.text_input("Search job title or company")

    filtered = df[
        df["Job Title"].str.contains(
            search, case=False, regex=False
        )
        | df["Company"].str.contains(
            search, case=False, regex=False
        )
    ]

    st.dataframe(
        filtered,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Match Score": st.column_config.ProgressColumn(
                "Match Score",
                min_value=0,
                max_value=100,
                format="%d%%"
            )
        }
    )

with tab2:

    st.subheader("Application Readiness")

    for row in results:

        with st.expander(
            f'{row["Job Title"]} — {row["Match Score"]}%'
        ):

            st.write("Company:", row["Company"])
            st.write("Location:", row["Location"])
            st.write("Missing skills:", row["Missing Skills"])

            if row["Decision"] == "Ready for review":
                st.success("Qualification checks passed.")
            else:
                st.warning("Further qualification review required.")

            st.caption(
                "Illustrative rule-based screening. "
                "The original agent uses local LLM evaluation."
            )

    st.subheader("Application Safeguards")

    st.write("✅ United States location filtering")
    st.write("✅ Mandatory qualification checks")
    st.write("✅ Employer eligibility review")
    st.write("✅ Duplicate application prevention in original system")
    st.write("✅ Live submissions disabled in this demo")

with tab3:

    st.subheader("Original Application Architecture")

    st.graphviz_chart('''
        digraph {
            rankdir=TB
            node [shape=box, style=rounded]
            Discovery -> Ranking
            Ranking -> LLM_Screening
            LLM_Screening -> Eligibility_Checks
            Eligibility_Checks -> Application_Review
            Application_Review -> Submission_Channel
            Submission_Channel -> SQLite_Tracker
            SQLite_Tracker -> Dashboard
            Email_Monitor -> Dashboard
        }
    ''')

    st.markdown("""
    **Original technology stack**

    - Python
    - Ollama and Llama 3.2
    - Streamlit
    - SQLite
    - Playwright
    - Gmail API
    - Tsenta API
    - Git and GitHub
    - Automated unit testing
    """)

with tab4:

    st.subheader("Recorded Development Results")

    x, y, z = st.columns(3)

    x.metric("Employer Portals", 69)
    y.metric("Listings Discovered", "9,395")
    z.metric("Passing Automated Tests", 13)

    st.caption(
        "Historical results from the original local project. "
        "These are not live demo statistics."
    )

    st.subheader("Implemented Features")

    st.markdown("""
    - Multi-source job discovery
    - LLM-based resume screening
    - Resume and cover letter preparation
    - Guarded application workflows
    - Recruiter email monitoring
    - Interview preparation
    - Background service orchestration
    """)

    st.warning(
        "Live autonomous submission remains pending "
        "real-world verification."
    )

st.divider()

st.caption(
    "Autonomous AI Job Agent | Personal Engineering Project | 2026"
)
