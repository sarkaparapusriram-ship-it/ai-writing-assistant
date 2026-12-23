# AI Writing Assistant

An AI-powered writing assistant built using Python, Streamlit, and Groq API. It helps users generate different types of content quickly using Large Language Models (LLMs).

## Features

- **Blog Writer** – Generate blog posts on any topic.
- **Email Drafter** – Create professional emails.
- **Code Explainer** – Understand Python code with AI-generated explanations.
- **Social Media Writer** – Generate engaging social media content.
- **Custom Writing Tone** – Choose the tone of generated content.
- **Creativity Control** – Adjust AI creativity using a temperature slider.
- **Generation History** – Save and view previously generated content.
- **History Search** – Search past writing results.
- **Download Content** – Download generated writing.

## Technologies Used

- Python
- Streamlit
- Groq API
- Groq Python SDK
- python-dotenv
- JSON

## Project Structure

```text
ai-writing-assistant/
├── app.py
├── main.py
├── prompts.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env (not uploaded to GitHub)
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-writing-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

**Important:** Never upload your API key to GitHub.

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use

1. Launch the application.
2. Select a writing mode.
3. Enter your topic, prompt, or code.
4. Choose your preferred writing tone.
5. Adjust the creativity level.
6. Click Generate.
7. View, search, or download generated content.

## Technologies and Concepts

- Python application development
- Large Language Model integration
- Prompt engineering
- API integration
- Streamlit UI development
- JSON-based history storage
- Environment variable management

## Project Objective

The objective of this project is to build a practical AI-powered writing tool that simplifies content creation using Large Language Models.

## Author

Sriram

## Future Enhancements

- PDF and document writing support
- Additional writing templates
- Advanced prompt customization
- Improved content editing features
- More AI-powered writing tools