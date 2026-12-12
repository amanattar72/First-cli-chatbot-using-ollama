# Ollama Python CLI Chatbot 🤖

A simple AI-powered command-line chatbot built using **Python, Ollama, and Mistral LLM**.

This project allows users to interact with a locally running Large Language Model (LLM) through a terminal interface. It uses the Ollama API to generate AI responses without requiring an external cloud-based AI API.

## 🚀 Features

- Interactive command-line chatbot.
- Runs locally using Ollama.
- Uses Mistral LLM for generating responses.
- Configurable LLM provider through environment variables.
- Customizable system prompt.
- REST API integration using Python Requests.
- Environment variable management using Python Dotenv.
- Handles connection errors and invalid requests.
- Exit chatbot using `stop` or `exit`.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Run LLMs locally |
| Mistral | Language model |
| Requests | HTTP API communication |
| Python Dotenv | Environment configuration |

## 📁 Project Structure

```text
ollama-python-cli-chatbot/
│
├── chatbot.py
├── config.py
├── providers.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 💬 Example Usage

```text
========================================
      Simple OLLAMA CLI chatbot
========================================

Provider : OLLAMA
Model : mistral:latest

You : Hello!

Assistant: Hello! How can I help you today?

You : What is Python?

Assistant: Python is a high-level, general-purpose
programming language...

You : exit

GoodBye!!
```

## 📚 What I Learned

Through this project, I explored:

- Integrating Large Language Models with Python.
- Working with locally hosted AI models.
- Managing environment variables using Python Dotenv.
- Handling HTTP requests and connection errors.
- Structuring Python projects using multiple modules.
- Building an interactive command-line application.
