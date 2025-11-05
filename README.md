# 🤖 Personal Course Note Chatbot

This project is a simple yet powerful chatbot that answers questions based on your personal course notes. It runs 100% locally on your machine, ensuring your data remains private.

It uses a technique called **Retrieval-Augmented Generation (RAG)** to find the most relevant information from your documents and then uses a local Large Language Model (LLM) to generate a natural, accurate answer.

## ✨ Core Features

* **100% Private:** Your documents and questions never leave your computer.
* **Powered by Local Models:** Uses [Ollama](https://ollama.com/) to run powerful LLMs (like Llama 3) and Hugging Face sentence-transformers for embeddings. No API keys or fees required.
* **Extensible:** Can read multiple file types (`.pdf`, `.docx`, `.pptx`, `.txt`, and more) from a single folder.
* **Persistent:** Saves your document index to disk, allowing for near-instant startups after the first run.
* **Framework:** Built with the [LlamaIndex](https://www.llamaindex.ai/) framework.

---

## 🔧 Setup and Installation

### Prerequisites

1.  **Python:** Make sure you have Python 3.10 or newer installed.
2.  **Ollama:** You must [install Ollama](https://ollama.com/) for your OS (macOS, Windows, or Linux). This will run the "brain" (the LLM) locally.

### Step 1: Download the LLM

After installing Ollama, pull the `llama3` model. Open your terminal (not the VS Code one) and run:

```bash
ollama run llama3
```
*(This will download the model and open a chat. You can type `/bye` to exit.)*

### Step 2: Set Up the Project

1.  **Create Project Folder:** Create your project folder (e.g., `CHATBOT`).
2.  **Create Virtual Environment:** Open a terminal in your project folder and create a virtual environment:
    ```bash
    python -m venv venv
    ```
3.  **Activate Environment:**
    * **On macOS/Linux:** `source venv/bin/activate`
    * **On Windows:** `.\venv\Scripts\activate`

4.  **Install Dependencies:** Create a file named `requirements.txt`, paste the contents below into it, and then run `pip install -r requirements.txt`.

    **`requirements.txt`**
    ```txt
    llama-index
    pypdf
    llama-index-embeddings-huggingface
    llama-index-llms-ollama
    python-docx
    python-pptx
    ```
    **Install command:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 🚀 How to Use

1.  **Add Your Notes:**
    * Create a folder named `data` in your project directory.
    * Drop all your course notes (`.pdf`, `.docx`, `.pptx`, `.txt`, etc.) into this `data` folder.

2.  **Run the Chatbot:**
    * Make sure your Ollama application is running in the background.
    * In your terminal (with the `venv` active), run the main script:
        ```bash
        python main.py
        ```

3.  **First-Time Run:**
    * The script will detect no `storage` folder exists.
    * It will load all your documents, create the vector index, and save it to a new `./storage` folder. This may take a few minutes, depending on the number of documents.

4.  **Subsequent Runs:**
    * The script will instantly load the saved index from `./storage` and be ready to chat in seconds.

5.  **Start Asking Questions!**
    * Once you see the `✅ Chatbot is ready!` prompt, type your questions about your course material.
    * Type `exit` to quit the session.

---

## 📂 Project Structure

```
CHATBOT/
├── data/
│   ├── course_notes_1.pdf
│   ├── lecture_slides.pptx
│   └── lab_manual.docx
│
├── storage/
│   ├── (This folder is auto-generated to store the index)
│
├── venv/
│   ├── (Python virtual environment)
│
├── main.py             # The main chatbot script
├── README.md           # You are here!
└── requirements.txt    # List of Python dependencies
```