# AI Chatbot

A web-based AI chatbot built with Python and Flask, powered by the Groq API.

## Overview

This project is an AI-powered chatbot that allows users to interact with an AI assistant through a web interface. It uses the Groq API to process conversations and generate responses using the `openai/gpt-oss-20b` model.

Beyond building the application, this project explores containerization and automation by using Docker to package the application and GitHub Actions to automate Continuous Integration.

The application is deployed on Render.

## Live Demo

**Try the chatbot:** https://chatbot-7ks1.onrender.com/

## Features

- Interactive AI chatbot.
- AI-generated responses powered by Groq.
- Conversation history support.
- Flask-based backend.
- Docker containerization.
- Automated CI pipeline using GitHub Actions.
- Deployment on Render.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| Flask | Backend web framework |
| Groq API | AI response generation |
| GPT-OSS-20B | Language model |
| Docker | Application containerization |
| GitHub Actions | Continuous Integration |
| Render | Application hosting |

## Project Structure

```text
chatbot/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .dockerignore
├── .gitignore
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

### File Description

- `app.py` – Contains the Flask application and chatbot logic.
- `requirements.txt` – Lists the Python dependencies required by the project.
- `Dockerfile` – Defines how the application is packaged into a Docker image.
- `.dockerignore` – Specifies files and directories excluded from the Docker build context.
- `.gitignore` – Specifies files and directories Git should ignore.
- `.github/workflows/ci.yml` – Defines the GitHub Actions workflow for Continuous Integration.
- `README.md` – Provides documentation for the project.

## Getting Started

### Prerequisites

Ensure you have the following installed:

- Python 3.11
- Git
- Docker Desktop (if you want to run the containerized version)
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/sub-glitch/chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

The chatbot requires a Groq API key to generate responses.

On Windows Command Prompt, set the environment variable:

```cmd
set GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual API key.

**Security note:** Never upload your API key or other sensitive credentials to GitHub. Keep them in environment variables or a secure secrets manager.

### 7. Run the Application

Start the Flask application:

```bash
python app.py
```

Once the server starts, open your browser and navigate to:

http://127.0.0.1:5000

## Running with Docker

The application can also be built and run inside a Docker container.

### 1. Build the Docker Image

```bash
docker build -t ai-chatbot:v1 .
```

### 2. Run the Container

First, ensure that `GROQ_API_KEY` is set in your terminal.

Then run:

```bash
docker run --rm -p 10000:10000 -e GROQ_API_KEY ai-chatbot:v1
```

### 3. Access the Application

Open:

```text
http://localhost:10000
```

## Continuous Integration (CI)

This project uses GitHub Actions to automate Continuous Integration.

The workflow is defined in:

```text
.github/workflows/ci.yml
```

It is triggered whenever code is pushed to the `main` branch.

### CI Pipeline

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.11.
3. Installs the project dependencies.
4. Performs a Python syntax check.
5. Builds the Docker image.
6. Starts the application container.
7. Runs an HTTP smoke test to check that the application responds.
8. Cleans up the test container.

This helps identify issues before changes are deployed.

## Continuous Deployment (CD)

The application is hosted on Render and connected to the GitHub repository.

Render is configured to deploy after CI checks pass.

This creates the following workflow:

```text
Code Changes
     |
     v
Push to GitHub (main)
     |
     v
GitHub Actions
     |
     v
Run CI Pipeline
     |
     v
CI Checks Pass?
     |
     v
Render Deployment
     |
     v
Updated Application Live
```

This setup helps ensure that changes are checked before being deployed.

## Author

**Uleko Samuel**

GitHub: [sub-glitch](https://github.com/sub-glitch)

---

*Built as a hands-on project to explore AI application development, Docker containerization, and CI/CD automation.*