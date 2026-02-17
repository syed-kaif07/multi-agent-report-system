import streamlit as st
from research_and_blog_crew.crew import ResearchAndBlogCrew

# -----------------------------
# Session State Initialization
# -----------------------------

if "generated_text" not in st.session_state:
    st.session_state.generated_text = ""

if "stop_generation" not in st.session_state:
    st.session_state.stop_generation = False

if "is_generating" not in st.session_state:
    st.session_state.is_generating = False


# -----------------------------
# Page Config
# -----------------------------

st.set_page_config(
    page_title="AI Report Generator",
    layout="centered"
)

st.title("🤖 AI Report Generator using CrewAI")
st.markdown("---")

# -----------------------------
# User Input
# -----------------------------

topic = st.text_input("Enter your topic")

col1, col2 = st.columns(2)

with col1:
    generate = st.button("🚀 Generate")

with col2:
    stop = st.button("🛑 Stop")

if stop:
    st.session_state.stop_generation = True
    st.session_state.is_generating = False


# -----------------------------
# Generate
# -----------------------------

if generate and topic:

    st.session_state.generated_text = ""
    st.session_state.stop_generation = False
    st.session_state.is_generating = True

    with st.spinner("Generating report..."):

        try:
            crew_instance = ResearchAndBlogCrew()
            result = crew_instance.crew().kickoff(inputs={"topic": topic})

            if isinstance(result, dict) and "raw" in result:
                content = result["raw"]
            else:
                content = str(result)

            # Simulated streaming
            output_box = st.empty()

            words = content.split()

            for i, word in enumerate(words):

                if st.session_state.stop_generation:
                    break

                st.session_state.generated_text += word + " "
                output_box.markdown("## 📄 Generated Content")
                output_box.write(st.session_state.generated_text)

        except Exception as e:
            st.error(str(e))

    st.session_state.is_generating = False


# -----------------------------
# Final Output + Download
# -----------------------------

if st.session_state.generated_text:
    st.download_button(
        label="⬇️ Download Report",
        data=st.session_state.generated_text,
        file_name="generated_report.txt",
        mime="text/plain"
    )


