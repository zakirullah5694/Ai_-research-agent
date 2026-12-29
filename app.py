
import streamlit as st

from research_agent import create_research_report


# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)


# Application heading
st.title("🔬 AI Research Agent")

st.markdown(
    """
    ### Your intelligent research assistant

    Enter any research topic and let AI search the internet,
    analyze information, and generate a professional report.
    """
)

st.divider()


# Research input
topic = st.text_area(
    "Enter your research topic",
    placeholder="Example: Artificial Intelligence in Healthcare",
    height=120
)


# Report depth
depth = st.selectbox(
    "Select report depth",
    [
        "Short Report",
        "Medium Report",
        "Detailed Report"
    ]
)


# Generate report button
if st.button(
    "🚀 Generate Research Report",
    type="primary",
    use_container_width=True
):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        groq_api_key = st.secrets.get(
            "GROQ_API_KEY",
            ""
        )

        if not groq_api_key:

            st.error(
                "Groq API key is missing. "
                "Please configure it in Streamlit Secrets."
            )

        else:

            try:

                with st.spinner(
                    "AI Research Agent is researching your topic..."
                ):

                    report = create_research_report(
                        topic=topic,
                        depth=depth,
                        groq_api_key=groq_api_key
                    )

                st.success("Research report generated!")

                st.markdown("---")

                st.subheader("📄 Your Research Report")

                st.markdown(report)

                st.download_button(
                    label="📥 Download Research Report",
                    data=report,
                    file_name="research_report.md",
                    mime="text/markdown",
                    use_container_width=True
                )

            except Exception as e:

                st.error(
                    "Something went wrong while generating "
                    "the research report."
                )

                st.exception(e)
