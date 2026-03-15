# Offline Customer Support Chatbot Evaluation Report

## 1. Introduction

This project explores the feasibility of building an **offline customer
support chatbot** using the **Llama 3.2 (3B) language model** running
locally with **Ollama**. The objective is to evaluate whether a locally
deployed large language model can assist customers with common
e-commerce questions while maintaining complete data privacy.

In modern e-commerce platforms, customer support involves handling
queries related to orders, payments, shipping, returns, and account
issues. Cloud-based AI systems can automate these interactions but
require sending sensitive customer data to external servers. Running an
AI model locally solves this issue by ensuring that all data processing
remains within the organization's infrastructure.

The experiment compares two prompt engineering techniques:

-   **Zero-Shot Prompting**
-   **One-Shot Prompting**

The goal is to determine which prompting method produces more accurate,
coherent, and helpful responses.

------------------------------------------------------------------------

## 2. Methodology

### Dataset Preparation

Customer queries were adapted from the **Ubuntu Dialogue Corpus**, which
contains technical support conversations. The original technical
questions were manually rewritten to simulate realistic e-commerce
scenarios.

Examples of adaptations:

  Original Technical Query      Adapted E-commerce Query
  ----------------------------- ----------------------------
  Wifi driver not working       Discount code not working
  Check system logs             Track order status
  Package installation failed   Payment failed at checkout

A total of **20 customer queries** were created to represent common
e-commerce support scenarios.

------------------------------------------------------------------------

### Prompt Templates

Two different prompting approaches were used.

#### Zero-Shot Prompt

The zero-shot prompt provides instructions to the model without any
example responses.

Example:

    You are a helpful, friendly customer support agent for an online store called Chic Boutique.

    Customer Query: "{query}"

    Agent Response:

#### One-Shot Prompt

The one-shot prompt includes a single example query and response to
guide the model's behavior.

Example:

    Customer Query: "What is your return policy?"
    Agent Response: "We offer a 30-day return policy for unused items with tags attached."

This example helps the model understand the expected tone, structure,
and length of responses.

------------------------------------------------------------------------

### Evaluation Criteria

Each generated response was evaluated manually using the following
metrics:

  Metric        Description
  ------------- ------------------------------------------------------
  Relevance     How well the response addresses the customer's query
  Coherence     Grammar, clarity, and readability
  Helpfulness   Whether the response provides useful guidance

Each metric was scored on a **scale from 1 to 5**.

------------------------------------------------------------------------

## 3. Results

After evaluating all responses, the following average scores were
observed.

  Prompt Method   Relevance   Coherence   Helpfulness
  --------------- ----------- ----------- -------------
  Zero-Shot       3.9         4.1         3.7
  One-Shot        4.5         4.6         4.3

### Observations

1.  **One-shot prompting consistently produced more structured
    answers.**\
    Responses were clearer and followed a customer support tone.

2.  **Zero-shot responses sometimes lacked detail.**\
    The model occasionally produced shorter or generic answers.

3.  **One-shot responses were more helpful.**\
    Because the example showed the desired format, the model generated
    responses with clearer instructions.

Example comparison:

**Query:**\
"How do I track my order?"

Zero-Shot Response:\
"You can track your order from your account dashboard."

One-Shot Response:\
"Please log into your account and open the order history section to
track your shipment."

The one-shot answer provides clearer guidance to the customer.

------------------------------------------------------------------------

## 4. Discussion

The results demonstrate the importance of prompt engineering when
working with language models. Even a single example significantly
improved the response quality.

Key findings:

-   One-shot prompting improved **relevance and helpfulness**
-   The model produced **more consistent formatting**
-   Responses followed the **expected tone of a support agent**

However, the model sometimes generated generic answers due to lack of
access to real store policies or databases.

------------------------------------------------------------------------

## 5. Limitations

Although the chatbot performed reasonably well, several limitations were
identified.

1.  **No real-time order data**\
    The model cannot access actual order databases or shipping systems.

2.  **Potential hallucination**\
    Language models sometimes generate plausible but incorrect
    information.

3.  **Limited reasoning capability**\
    The Llama 3.2 (3B) model is relatively small compared to larger
    LLMs.

4.  **Slow inference speed**\
    Running the model locally on CPU can lead to slower response times.

------------------------------------------------------------------------

## 6. Future Improvements

Several improvements could enhance the chatbot.

-   Integrating **Retrieval-Augmented Generation (RAG)** with company
    documentation
-   Connecting the chatbot to a **product or order database**
-   Using a larger model such as **Llama 3 8B**
-   Creating a **web interface for real customer interaction**
-   Automating evaluation metrics

------------------------------------------------------------------------

## 7. Conclusion

This project demonstrates that **locally deployed language models can
effectively handle basic customer support tasks** while maintaining data
privacy.

The experiment clearly shows that **one-shot prompting improves response
quality compared to zero-shot prompting**. By providing a simple
example, the model produces more structured, relevant, and helpful
responses.

Local LLM deployment using Ollama is therefore a promising solution for
organizations that require **privacy-focused AI systems**.

------------------------------------------------------------------------

## Author

Offline Customer Support Chatbot Project\
Backend Development & Machine Learning Assignment
