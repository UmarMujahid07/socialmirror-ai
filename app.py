import os
import streamlit as st
from dotenv import load_dotenv

from socialmirror.exceptions import InputValidationError, ModelServiceError
from socialmirror.model_gateway import HuggingFaceGateway
from socialmirror.service import analyze_message, create_rewrite

load_dotenv()
st.set_page_config(page_title="SocialMirror AI", page_icon="🪞", layout="wide")

st.title("🪞 SocialMirror AI")
st.caption("Communication intelligence: understand the tone, then express your message more clearly.")
st.info(
    "SocialMirror estimates emotional tone and communication style. It cannot know "
    "how another person will definitely react and does not provide psychological diagnoses."
)

with st.sidebar:
    st.header("Model connection")
    env_token = os.getenv("HF_TOKEN", "")
    token = st.text_input(
        "Hugging Face access token",
        value=env_token,
        type="password",
        help="Used only for hosted inference during this session. Do not share your token."
    )
    st.caption("Create a token with permission to call Inference Providers on your Hugging Face account.")

message = st.text_area(
    "Your message",
    height=180,
    max_chars=1000,
    placeholder="Paste or write the message you want to review..."
)
st.caption(f"{len(message)} / 1000 characters")

c1, c2 = st.columns(2)
with c1:
    analyze_clicked = st.button("Analyze message", type="primary", use_container_width=True)
with c2:
    rewrite_style = st.selectbox("Rewrite style", ["professional", "friendly", "diplomatic"])
    rewrite_clicked = st.button("Rewrite message", use_container_width=True)

if analyze_clicked or rewrite_clicked:
    if not token.strip():
        st.error("Enter your Hugging Face access token in the sidebar first.")
    else:
        try:
            gateway = HuggingFaceGateway(token)
            if analyze_clicked:
                with st.spinner("Analyzing emotional tone and communication style..."):
                    result = analyze_message(message, gateway)
                st.subheader("Analysis")
                a, b = st.columns(2)
                a.metric("Detected emotion", result["emotion"]["label"].title(),
                         f"{result['emotion']['score']:.0%} model score")
                b.metric("Estimated communication style",
                         result["communication_style"]["label"].title(),
                         f"{result['communication_style']['score']:.0%} model score")
                st.write(result["perception"])
                with st.expander("Emotion model scores"):
                    st.bar_chart({x["label"]: x["score"] for x in result["emotion"]["scores"]})
                with st.expander("Communication-style model scores"):
                    st.bar_chart({x["label"]: x["score"] for x in result["communication_style"]["scores"]})
            if rewrite_clicked:
                with st.spinner("Rewriting while preserving the message's intent..."):
                    result = create_rewrite(message, rewrite_style, gateway)
                st.subheader("Your rewrite")
                left, right = st.columns(2)
                left.text_area("Original", result["original"], height=180, disabled=True)
                right.text_area("Rewritten", result["rewritten"], height=180, disabled=True)
                st.caption("Review the rewrite before sending. Generated wording may change nuance.")
        except InputValidationError as exc:
            st.warning(str(exc))
        except ModelServiceError as exc:
            st.error(str(exc))
        except Exception:
            st.error("Something unexpected happened. Please try again.")

st.divider()
st.caption("Privacy: this app does not create accounts or store message history. Text is sent to the selected hosted model provider for inference.")
