# Setup Instructions

This guide explains how to install the required tools and run the
**Offline Customer Support Chatbot using Ollama and Llama 3.2**.

------------------------------------------------------------------------

## 1. Install Ollama

Download Ollama from the official website:

https://ollama.com/download

Install it according to your operating system.

Verify installation:

    ollama --version

------------------------------------------------------------------------

## 2. Download the Llama 3.2 Model

Pull the model using Ollama:

    ollama pull llama3.2:3b

This will download the model (about 2GB).

You can test the model interactively:

    ollama run llama3.2:3b

Exit the interactive mode with:

    /bye

------------------------------------------------------------------------

## 3. Create Project Directory

Create a project folder:

    mkdir offline-chatbot-ollama
    cd offline-chatbot-ollama

Create the required structure:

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

## 4. Create a Python Virtual Environment

Inside the project directory run:

    python3 -m venv venv

Activate the environment.

### Linux / macOS

    source venv/bin/activate

### Windows

    venv\Scripts\activate

------------------------------------------------------------------------

## 5. Install Required Python Libraries

Install dependencies:

    pip install requests datasets

Libraries used:

-   **requests** -- to communicate with the Ollama API
-   **datasets** -- to access the Ubuntu Dialogue Corpus

------------------------------------------------------------------------

## 6. Add Prompt Templates

Inside the **prompts/** directory create two files.

### zero_shot_template.txt

    You are a helpful, friendly, and concise customer support agent for an online store called 'Chic Boutique'.

    Customer Query: "{query}"

    Agent Response:

### one_shot_template.txt

    You are a helpful, friendly, and concise customer support agent for an online store called 'Chic Boutique'.

    --- EXAMPLE START ---
    Customer Query: "What is your return policy?"
    Agent Response: "We offer a 30-day return policy for unused items with tags attached."
    --- EXAMPLE END ---

    Customer Query: "{query}"

    Agent Response:

------------------------------------------------------------------------

## 7. Run the Chatbot

Make sure Ollama is running, then execute:

    python chatbot.py

The script will:

1.  Load prompt templates
2.  Send queries to the Llama 3.2 model
3.  Receive responses
4.  Save results to:

```{=html}
<!-- -->
```
    eval/results.md

------------------------------------------------------------------------

## 8. Evaluate Results

Open the results file:

    eval/results.md

Add manual scores for:

-   Relevance (1--5)
-   Coherence (1--5)
-   Helpfulness (1--5)

These scores will be used in the final analysis report.

------------------------------------------------------------------------

## 9. Generate the Final Report

Use the evaluation results to complete:

    report.md

The report should include:

-   Introduction
-   Methodology
-   Results and analysis
-   Limitations
-   Conclusion

------------------------------------------------------------------------

## Troubleshooting

### Ollama server not responding

Ensure Ollama is running and accessible:

    http://localhost:11434

### Slow responses

Running LLMs on CPU can be slow. This is normal for local models.

------------------------------------------------------------------------

## Completed Setup

Once everything is configured, your chatbot will run locally and
generate responses without sending any data to external APIs.
