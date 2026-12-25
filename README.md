# Ollama LLM Chatbot

## Overview

Ollama LLM Chatbot is a simple conversational AI application developed using Python and Ollama. It uses the **Llama 3.2 (1B)** language model to generate responses to user queries through an interactive command-line interface.

The chatbot maintains conversation history, allowing it to use previous messages as context while responding to new questions.

## Features

- **AI-Powered Conversations:** Generates responses using the Llama 3.2 (1B) model.
- **Conversation History:** Maintains previous user messages and AI responses throughout the session.
- **Interactive CLI:** Allows users to communicate with the chatbot directly through the terminal.
- **Continuous Conversation:** Supports multiple questions without restarting the program.
- **Exit Functionality:** Type `exit` to terminate the chatbot.
- **Empty Input Handling:** Ignores empty user inputs.

## Technologies Used

- Python
- Ollama
- Llama 3.2 (1B)
- Ollama Python Library

## Project Structure

```text
Ollama-LLM-Chatbot/
│
├── 7_LLM_Chatbot.py
└── README.md
```

## Prerequisites

1. Python installed on your system.
2. Ollama installed and running.
3. Llama 3.2 (1B) model downloaded.

## Installation and Setup

### Step 1: Install Ollama

Download and install Ollama from:

https://ollama.com/

### Step 2: Download the Llama 3.2 Model

Open your terminal and execute:

```bash
ollama pull llama3.2:1b
```

### Step 3: Install Python Dependency

```bash
pip install ollama
```

### Step 4: Clone the Repository

```bash
git clone https://github.com/your-username/Ollama-LLM-Chatbot.git
```

### Step 5: Navigate to the Project Directory

```bash
cd Ollama-LLM-Chatbot
```

### Step 6: Run the Chatbot

```bash
python 7_LLM_Chatbot.py
```

## Sample Output

```text
Marvellous python tutor
Type exit to stop

----------------------------------------

You : What is Python?

Marvellous AI : Python is a high-level,
interpreted programming language...

----------------------------------------

You : What is machine learning?

Marvellous AI : Machine learning is a branch
of artificial intelligence...

----------------------------------------

You : exit

Thank you for using marvellous bot
```

*Note: The AI responses shown above are illustrative. Actual responses depend on the model.*

## How It Works

1. The chatbot initializes a conversation with a system message.
2. It accepts questions from the user.
3. User messages are appended to the conversation history.
4. The Ollama `chat()` function sends the conversation to the Llama 3.2 model.
5. The model generates a response based on the conversation context.
6. The generated response is displayed and stored in the conversation history.
7. The process continues until the user enters `exit`.

## Future Improvements

- Add a graphical user interface using Streamlit.
- Implement conversation saving and loading.
- Add support for multiple Ollama language models.
- Improve system prompts for more relevant responses.
- Add error handling for Ollama connection and model availability.

## Author

Aarti Wamane

GitHub: https://github.com/aartiwamane

---

**Note:** This project runs the language model locally through Ollama. Make sure Ollama is running and the required model is available before starting the chatbot.
