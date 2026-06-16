# Python Runnables, Tools & Agents — LangChain Project

A hands-on learning project exploring **LangChain's LCEL (LangChain Expression Language)** — building chains, runnables, parallel pipelines, and agent tools using the Mistral AI model.

---

## Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Scripts](#scripts)
- [Setup & Installation](#setup--installation)
- [Environment Variables](#environment-variables)
- [Requirements](#requirements)
- [Author](#author)

---

## Overview

This project covers core LangChain concepts step by step:

- Building sequential LLM chains using LCEL (`|` pipe operator)
- Running parallel chains with `RunnableParallel`
- Passing data through pipelines with `RunnablePassthrough`
- Dynamically routing inputs with `RunnableLambda`
- Understanding the deprecated `LLMChain` approach vs. modern LCEL

---

## Project Structure

```
Python-Runnables-Tools-Agents-Project/
├── runnables/
│   ├── sequence-runnable.py
│   ├── sequence-runnable-manual.py
│   ├── sequence-runnable-chains-deprecated.py
│   ├── parallel-runnable.py
│   ├── parallel-runnable-dynamic-prompt-with-runnable-lambda.py
│   └── runnable-passthrough.py
├── tools/
├── .env                        # API keys (never committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Scripts

### `runnables/sequence-runnable.py`
Builds a simple sequential chain using the LCEL pipe syntax:
```
prompt | model | parser
```
Asks the model to explain a topic in simple words.

---

### `runnables/sequence-runnable-manual.py`
Demonstrates the same sequential flow but invoked **manually** step by step — formatting the prompt, calling the model, and parsing output — without using the `|` operator.

---

### `runnables/sequence-runnable-chains-deprecated.py`
Shows the **deprecated** `LLMChain` approach for reference and comparison against modern LCEL.

---

### `runnables/parallel-runnable.py`
Uses `RunnableParallel` to run **two chains simultaneously** with different prompts:
- `short` — explains a topic in 1–2 lines
- `detailed` — explains a topic in depth

Both chains run in parallel and return results together.

---

### `runnables/parallel-runnable-dynamic-prompt-with-runnable-lambda.py`
Extends parallel execution with `RunnableLambda` to allow **each branch to receive a different input dynamically**:
- `short` branch receives `{"topic": "Machine Learning"}`
- `detailed` branch receives `{"topic": "Deep Learning"}`

---

### `runnables/runnable-passthrough.py`
Chains two sequences together:
1. First chain generates Python code for a given task.
2. Second chain uses `RunnablePassthrough` to carry the raw code forward while simultaneously generating a plain-English explanation — both returned in the final result.

---

## Setup & Installation

**1. Clone the repository**
```bash
git clone <your-repo-url>
cd Python-Runnables-Tools-Agents-Project
```

**2. Create and activate a virtual environment**
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root (see [Environment Variables](#environment-variables) below).

**5. Run any script**
```bash
python runnables/sequence-runnable.py
```

---

## Environment Variables

Create a `.env` file in the project root directory and add the required API keys for the LLM provider(s) you are using.

> The `.env` file is listed in `.gitignore` and will **never be committed** to version control. Do not share or expose its contents.

---

## Requirements

```
langchain
langchain-core
langchain-openai
python-dotenv
langchain-mistralai
langchain-community
```

Install with:
```bash
pip install -r requirements.txt
```

---

## Author

**Swapnil Menkar**

- Mobile: [+91 8149005578](tel:+918149005578)
- LinkedIn: [linkedin.com/in/swapnil-menkar-7051852b](https://www.linkedin.com/in/swapnil-menkar-7051852b/)

---

> This project is built for learning and experimentation with LangChain's LCEL, runnables, and agentic patterns.
