# DocuMind 🧠

DocuMind is a private, local Retrieval-Augmented Generation (RAG) application that runs entirely on a Raspberry Pi. It uses a local LLM to answer questions about a personal collection of documents, all without relying on any cloud services.

This project was built to explore the capabilities of running AI models on low-power hardware while ensuring 100% data privacy.

## Features
- **Local & Private:** All documents and queries are processed on your device. Nothing is sent to the cloud.
- **Interactive Chat:** Ask questions and get answers in a simple command-line interface.
- **Persistent Memory:** Uses a FAISS vector store that is saved locally for fast startup times.
- **Powered by LangChain and Ollama:** Built on top of powerful, open-source AI tools.

## Setup and Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/mihapetreus/DocuMind.git
    cd DocuMind
    ```

2.  **Create a Python virtual environment and activate it:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt 
    ```
    *(Note: We will create the requirements.txt file in a moment!)*

4.  **Set up Ollama:** Install Ollama and pull a model (e.g., `mistral` or `tinyllama`).
    ```bash
    ollama pull mistral
    ```

5.  **❗ Add Your Documents:**
    Create a folder named `documents` inside the `DocuMind` project directory and place your PDF files inside it.
    ```bash
    mkdir documents
    ```
    **This folder is intentionally not tracked by Git to protect user privacy.**

6.  **Run the application:**
    ```bash
    python3 documind.py
    ```
