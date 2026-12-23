
import json
import os
from datetime import datetime
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from groq import Groq


# ---------------- CONFIGURATION ----------------

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "openai/gpt-oss-20b"
HISTORY_FILE = Path("history.json")

st.set_page_config(
    page_title="AI Writing Assistant",
    page_icon="✍️",
    layout="wide"
)


# ---------------- HISTORY MANAGEMENT ----------------

def load_history():
    """Load saved generations from JSON."""

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if isinstance(history, list):
            return history

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_history(history):
    """Save all generations to JSON."""

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def normalize_history_item(item):
    """Handle older history records with different field names."""

    return {
        "mode": item.get("mode", "Unknown"),
        "input": item.get("input", item.get("topic", "Untitled")),
        "content": item.get("content", item.get("output", "")),
        "tone": item.get("tone", "Professional"),
        "creativity": item.get("creativity", 0.7),
        "timestamp": item.get(
            "timestamp",
            item.get("time", "Previous generation")
        )
    }


# ---------------- PROMPT TEMPLATES ----------------

def create_prompt(mode, user_input, tone, creativity):

    prompt_templates = {
        "Blog Writer": (
            "Write a complete, engaging blog article about the following topic. "
            "Include a suitable title, introduction, meaningful headings, "
            "detailed explanations, examples, conclusion, and a final takeaway."
        ),

        "Email Drafter": (
            "Draft a complete, well-structured email based on the following "
            "information. Include a suitable subject line, greeting, body, "
            "and professional closing."
        ),

        "Code Explainer": (
            "Explain the following code clearly. Describe its purpose, "
            "important lines, programming concepts, execution flow, "
            "and expected output where possible. "
            "If the input is not code, explain the related programming topic."
        ),

        "Social Media Writer": (
            "Create an engaging social media post based on the following topic. "
            "Use an attractive opening, clear message, relevant hashtags, "
            "and a suitable call to action."
        )
    }

    instructions = prompt_templates[mode]

    full_prompt = f"""
{instructions}

Writing tone: {tone}
Creativity level: {creativity}

User input:
{user_input}

Generate the complete content.
Do not give only an outline.
"""

    return full_prompt


# ---------------- AI GENERATION ----------------

def generate_content(mode, user_input, tone, creativity):

    if not API_KEY:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to your .env file."
        )

    client = Groq(api_key=API_KEY)

    prompt = create_prompt(
        mode,
        user_input,
        tone,
        creativity
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI Writing Assistant. "
                    "Generate complete, clear, accurate, and useful content."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=creativity,
        max_completion_tokens=4096
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The AI returned an empty response.")

    return content.strip()


# ---------------- SIDEBAR ----------------

st.sidebar.title("✍️ Writing Assistant")

mode = st.sidebar.selectbox(
    "Choose Writing Mode",
    [
        "Blog Writer",
        "Email Drafter",
        "Code Explainer",
        "Social Media Writer"
    ]
)

creativity = st.sidebar.slider(
    "Creativity Level",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

st.sidebar.write(f"Selected creativity: {creativity:.2f}")

tone = st.sidebar.selectbox(
    "Writing Tone",
    [
        "Professional",
        "Friendly",
        "Simple",
        "Creative",
        "Academic",
        "Casual"
    ]
)

st.sidebar.divider()

st.sidebar.info("Powered by Groq AI")


# ---------------- MAIN INTERFACE ----------------

st.title("✍️ AI Writing Assistant")

st.write(
    "Generate blogs, professional emails, code explanations, "
    "and social media posts."
)

if mode == "Blog Writer":
    input_label = "Enter your blog topic or idea"
    placeholder = "Example: Python programming for beginners"

elif mode == "Email Drafter":
    input_label = "Enter the email purpose and details"
    placeholder = "Example: Write an internship application email"

elif mode == "Code Explainer":
    input_label = "Enter your code or programming question"
    placeholder = "Paste Python code here..."

else:
    input_label = "Enter your social media topic or idea"
    placeholder = "Example: Benefits of learning Generative AI"


user_input = st.text_area(
    input_label,
    placeholder=placeholder,
    height=150
)


# ---------------- GENERATE CONTENT ----------------

if st.button("✨ Generate Content", type="primary"):

    if not user_input.strip():

        st.warning("Please enter a topic or some content first.")

    else:

        try:

            with st.spinner("AI is generating your content..."):

                content = generate_content(
                    mode,
                    user_input,
                    tone,
                    creativity
                )

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            new_item = {
                "mode": mode,
                "input": user_input,
                "content": content,
                "tone": tone,
                "creativity": creativity,
                "timestamp": timestamp
            }

            history = load_history()

            history.insert(0, new_item)

            save_history(history)

            st.session_state["generated_content"] = content

            st.session_state["last_mode"] = mode

            st.session_state["last_input"] = user_input

            st.success("Content generated and saved to history!")

        except Exception as error:

            st.error(f"Generation failed: {error}")


# ---------------- CURRENT OUTPUT ----------------

if "generated_content" in st.session_state:

    content = st.session_state["generated_content"]

    st.divider()

    st.subheader("📝 Generated Content")

    st.markdown(content)

    st.caption(
        f"Word count: {len(content.split())}"
    )

    st.download_button(
        label="📥 Download Content",
        data=content,
        file_name="generated_content.txt",
        mime="text/plain",
        key="download_current"
    )


# ---------------- GENERATION HISTORY ----------------

st.divider()

st.header("📚 Generation History")

history = [
    normalize_history_item(item)
    for item in load_history()
]

if history:

    search_query = st.text_input(
        "🔍 Search history",
        placeholder="Search topics or generated content..."
    )

    available_modes = [
        "All Modes",
        "Blog Writer",
        "Email Drafter",
        "Code Explainer",
        "Social Media Writer"
    ]

    selected_mode = st.selectbox(
        "Filter by Writing Mode",
        available_modes
    )

    filtered_history = []

    for item in history:

        matches_mode = (
            selected_mode == "All Modes"
            or item["mode"] == selected_mode
        )

        searchable_text = (
            item["input"] + " " + item["content"]
        ).lower()

        matches_search = (
            search_query.strip().lower() in searchable_text
        )

        if matches_mode and matches_search:
            filtered_history.append(item)

    st.caption(
        f"Showing {len(filtered_history)} "
        f"of {len(history)} saved generations"
    )

    if filtered_history:

        for index, item in enumerate(filtered_history):

            title = item["input"]

            content = item["content"]

            mode_name = item["mode"]

            timestamp = item["timestamp"]

            with st.expander(
                f"{mode_name} | {timestamp} | {title}"
            ):

                st.markdown("### Full Generated Content")

                st.markdown(content)

                st.caption(
                    f"Word count: {len(content.split())}"
                )

                st.download_button(
                    label="📥 Download This Content",
                    data=content,
                    file_name=f"history_{index + 1}.txt",
                    mime="text/plain",
                    key=f"history_download_{index}"
                )

    else:

        st.info("No history matches your search.")

    st.divider()

    if st.button("🗑️ Clear All History"):

        save_history([])

        st.success("History cleared successfully!")

        st.rerun()

else:

    st.info(
        "No saved history yet. Generate some content first!"
    )


# ---------------- FOOTER ----------------

st.divider()

st.caption("AI Writing Assistant | Python + Streamlit + Groq")
st.caption("Happy coding! 🚀")
