import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Medical RAG Evaluation",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("📊 Medical PDF RAG")
st.subheader("RAGAS Evaluation Dashboard")

st.markdown(
    "Performance evaluation of the Medical PDF Retrieval-Augmented Generation system."
)

st.divider()

# Actual RAGAS evaluation scores
scores = {
    "Faithfulness": 100.00,
    "Context Recall": 85.42,
    "Context Precision": 98.33,
    "Answer Relevancy": 87.03
}

# Average score
average_score = sum(scores.values()) / len(scores)

# Metric cards
col1, col2, col3, col4 = st.columns(4)

for col, (metric, score) in zip(
    [col1, col2, col3, col4],
    scores.items()
):
    with col:
        st.metric(
            label=metric,
            value=f"{score:.2f}%"
        )

st.divider()

# Overall performance
st.subheader("Overall Performance")

col1, col2 = st.columns([1, 2])

with col1:
    st.metric(
        label="Average RAGAS Score",
        value=f"{average_score:.2f}%"
    )

    st.progress(average_score / 100)

with col2:
    df = pd.DataFrame({
        "Metric": list(scores.keys()),
        "Score": list(scores.values())
    })

    fig = px.bar(
        df,
        x="Metric",
        y="Score",
        text="Score",
        title="RAGAS Evaluation Metrics",
        range_y=[0, 110]
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig.update_layout(
        yaxis_title="Score (%)",
        xaxis_title="",
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Detailed results
st.subheader("Evaluation Summary")

for metric, score in scores.items():

    st.write(f"**{metric}** — {score:.2f}%")

    st.progress(score / 100)

st.caption(
    "Evaluation Framework: RAGAS | "
    "Project: Medical PDF RAG Chatbot"
)