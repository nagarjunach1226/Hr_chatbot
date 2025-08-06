# HR Resource Query Chatbot

## Overview

HR Resource Query Chatbot is an AI-powered tool that helps HR teams quickly find employees by skills, experience, and availability. It combines FastAPI for backend, LangChain with Google Gemini for natural language search, and Streamlit for an interactive UI.

## Features

- Search employees by skill, experience, and project.
- Natural language queries and responses.
- FastAPI backend for structured API access.
- Streamlit web interface for easy interaction.
- Easily extensible employee data in JSON format.

## Architecture

- **FastAPI**: RESTful backend serving employee search endpoints.
- **LangChain + Google Gemini**: Handles natural language understanding and query generation.
- **Streamlit**: Frontend for user queries and displaying results.
- **Data**: Employee records stored in `data/employees.json`.

```
hr_chatbot/
├── data/
│   └── employees.json
├── main.py
├── streamlit_app.py
├── requirements.txt
├── .env
└── README.md
```

## Setup & Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd hr_chatbot
   ```

2. **Create and activate a virtual environment (optional)**

   ```bash
   python -m venv myenv
   # On Windows:
   myenv\Scripts\activate
   # On Mac/Linux:
   source myenv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your Google API key**
   Create a `.env` file in the project root:

   ```
   GOOGLE_API_KEY='your-google-api-key'
   ```

5. **Run the FastAPI backend**

   ```bash
   uvicorn main:app --reload
   ```

6. **Run the Streamlit frontend**
   ```bash
   streamlit run streamlit_app.py
   ```

## API Documentation

- **GET /employees**  
  Returns all employees.

- **POST /search**  
  Search employees by criteria (skills, experience, etc.).
  **Example request:**

  ```json
  {
    "query": "Find Python developers with 3+ years experience"
  }
  ```

  **Example response:**

  ```json
  [
    {
      "name": "Jane Doe",
      "skills": ["Python", "Django"],
      "experience": 4
    }
  ]
  ```

## AI Development Process

- **AI Coding Assistants Used:** GitHub Copilot, ChatGPT, Cursor.
- **How AI Helped:**
  - Generated boilerplate FastAPI and Streamlit code.
  - Suggested LangChain integration patterns.
  - Debugged API and UI issues.
  - Proposed optimizations for query parsing.
- **AI-Assisted vs Hand-Written:**  
  ~70% AI-assisted, 30% manual (especially for business logic and data modeling).
- **Interesting AI Solutions:**
  - AI-generated regex for skill extraction.
  - Automated test case scaffolding.
- **Manual Challenges:**
  - Customizing employee search logic for edge cases.
  - Integrating environment variable management securely.

## Technical Decisions

- **Gemini vs Open-Source Models:**  
  Chose Google Gemini for accuracy and cloud scalability. Open-source models (Ollama) considered for privacy, but Gemini offered better NLP for HR queries.
- **Local vs Cloud LLM:**  
  Cloud API preferred for ease of setup and maintenance. Local LLMs could reduce cost and improve privacy, but require more resources.
- **Performance/Cost/Privacy:**  
  Cloud LLMs offer high performance and easy scaling, but incur API costs and require careful handling of sensitive data.

## Future Improvements

- Add authentication and role-based access.
- Integrate calendar/availability data.
- Support for bulk employee uploads.
- Advanced analytics and reporting.
- Option for local LLM deployment.

## Data

Employee data is stored in [`data/employees.json`](data/employees.json). You can modify or extend this file to add more employees.

**Note:**

- Make sure your Google API key has access to Gemini models.
- For production, use environment variables or Streamlit secrets to manage API keys
