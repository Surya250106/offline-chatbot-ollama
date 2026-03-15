# Offline Customer Support Chatbot with Ollama and Llama 3.2

## Project Overview

This project demonstrates how to build an **offline customer support
chatbot** for a fictional e‑commerce store using **Ollama** and the
**Llama 3.2 (3B) language model**.\
The chatbot runs entirely on a local machine, ensuring that **no
customer data leaves the system**. This makes it useful for
organizations that must comply with privacy regulations such as GDPR,
CCPA, and India's DPDP Act.

The goal of this project is to: - Deploy a local Large Language Model
(LLM) - Build a Python client to communicate with the model - Implement
**zero‑shot and one‑shot prompting** - Evaluate response quality using a
structured rubric

------------------------------------------------------------------------

## Key Technologies

-   **Ollama** -- Local LLM runtime
-   **Llama 3.2 (3B)** -- Language model used for inference
-   **Python** -- Backend scripting language
-   **Requests Library** -- Used to send API requests to Ollama
-   **HuggingFace Datasets** -- Source of realistic dialogue queries
-   **Markdown** -- Used for logging and evaluation documentation

------------------------------------------------------------------------

## System Architecture

The system works using a simple architecture:

Python Script (chatbot.py)\
→ Sends HTTP request to Ollama API\
→ Ollama runs the Llama 3.2 model locally\
→ Model generates response\
→ Response returned as JSON\
→ Script logs results into eval/results.md

All processing happens locally without cloud APIs.

------------------------------------------------------------------------

## Project Structure

    offline-chatbot-ollama/

    README.md
    setup.md
    report.md
    chatbot.py

    prompts/
        zero_shot_template.txt
        one_shot_template.txt

    eval/
        results.md

------------------------------------------------------------------------

## Prompt Engineering

Two prompting strategies were used.

### Zero‑Shot Prompt

Provides instructions but **no examples**.

Example:

    You are a helpful customer support agent for Chic Boutique.

    Customer Query: "{query}"

    Agent Response:

### One‑Shot Prompt

Provides **one example** before the actual query.

Example:

    Customer Query: "What is your return policy?"
    Agent Response: "We offer a 30‑day return policy for unused items."

This helps guide the model toward the expected tone and format.

------------------------------------------------------------------------

## Dataset Preparation

Customer queries were adapted from the **Ubuntu Dialogue Corpus**, which
contains technical support conversations.

Example adaptation:

  Original Technical Query      Adapted E‑commerce Query
  ----------------------------- ----------------------------
  Wifi driver not working       Discount code not working
  Check system logs             Track order status
  Package installation failed   Payment failed at checkout

A total of **20 queries** were created to simulate customer support
interactions.

------------------------------------------------------------------------

## Running the Chatbot

### 1. Install Ollama

Download from:

https://ollama.com

### 2. Pull the Llama Model

    ollama pull llama3.2:3b

### 3. Install Python Dependencies

    pip install requests datasets

### 4. Run the Chatbot

    python chatbot.py

The script will generate responses and log them in:

    eval/results.md

------------------------------------------------------------------------

## Evaluation Methodology

Each response was evaluated manually using three metrics:

  Metric        Description
  ------------- -----------------------------------------
  Relevance     How well the response answers the query
  Coherence     Grammar and readability
  Helpfulness   Practical usefulness of the answer

Each metric was scored **1--5**.

------------------------------------------------------------------------

## Key Findings

After evaluation, the following trends were observed:

  Prompt Method   Relevance   Coherence   Helpfulness
  --------------- ----------- ----------- -------------
  Zero‑Shot       Moderate    Good        Moderate
  One‑Shot        Higher      Higher      Higher

### Observations

-   One‑shot prompting produced **more structured answers**
-   Responses followed a **consistent support‑agent tone**
-   The model sometimes generated **generic answers without real data
    access**

------------------------------------------------------------------------

## Limitations

-   The chatbot does not connect to real order databases
-   Some responses may be **generic or slightly inaccurate**
-   Local CPU inference can be slower than cloud models
-   Small models (3B parameters) have limited reasoning capability

------------------------------------------------------------------------

## Future Improvements

Possible improvements include:

-   Integrating **Retrieval Augmented Generation (RAG)**
-   Connecting the chatbot to a **product database**
-   Using larger models like **Llama 3 8B**
-   Adding a **web interface for users**

------------------------------------------------------------------------

## Conclusion

This project demonstrates that **local LLM deployment is a practical
solution for privacy‑sensitive applications**.\
Even with a relatively small model like **Llama 3.2 (3B)**, useful
customer support responses can be generated.

The experiment also confirms that **one‑shot prompting significantly
improves response quality** compared to zero‑shot prompting.

------------------------------------------------------------------------

## Author

Project implemented as part of a **Backend Development & Machine
Learning assignment** focusing on local LLM deployment and prompt
engineering.
