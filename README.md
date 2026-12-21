# Startupworld_AI_Chatbot


## Project Overview

The Startupworld AI Assistant is an AI-powered chatbot developed to support students, fresh graduates and experienced professionals visiting the Startupworld platform.

It provides an interactive conversational experience and helps users with general questions related to internships, career development, resume preparation and interview guidance.

## Features

- User category selection: Student, Fresher and Experienced Professional.
- Collects basic user profile information.
- AI-powered conversational responses.
- Startupworld-specific knowledge using a JSON knowledge file.
- Answers questions related to internships and career preparation.
- Simple and interactive Streamlit interface.

## Technologies Used

- Python
- Streamlit
- Ollama
- Llama 3.2
- JSON
- VS Code

## Project Structure

```text
Startupworld_AI_Chatbot/
│
├── app.py
├── chatbot.py
├── requirements.txt
│
├── data/
│   └── internship_faq.json
│
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone Startupworld_AI_Chatbot
```

### 2. Navigate to the project folder

```bash
cd Startupworld_AI_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and run Ollama

Download Ollama from https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2
```

### 7. Run the application

```bash
python -m streamlit run app.py
```

## Knowledge Integration

The chatbot uses `data/internship_faq.json` as its initial knowledge source to provide information about Startupworld, student services, internships, career guidance and application-related questions.

The chatbot is designed to avoid inventing internship vacancies or application information that is not available in its knowledge source.

## Project Status

Initial development, knowledge integration and local testing completed. Further improvements, including live internship data integration and deployment, are planned.

