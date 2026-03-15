import requests
import json

# Ollama API configuration
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def query_ollama(prompt):
    """
    Send prompt to Ollama and return generated response
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()

        result = json.loads(response.text)

        return result.get("response", "").strip()

    except requests.exceptions.RequestException as e:
        print("Error querying Ollama:", e)
        return "Error: Could not get response"


def load_template(path):
    """
    Load prompt template from file
    """
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def main():

    print("Loading prompt templates...")

    zero_template = load_template("prompts/zero_shot_template.txt")
    one_template = load_template("prompts/one_shot_template.txt")

    # 20 e-commerce customer queries
    queries = [

        "How do I track my order?",
        "My discount code is not working at checkout.",
        "Can I cancel my order after placing it?",
        "When will my order be delivered?",
        "I received the wrong item in my package.",
        "How do I return a product?",
        "Where can I see my order history?",
        "My payment failed but money was deducted.",
        "Do you offer international shipping?",
        "How long does delivery usually take?",
        "I forgot my account password.",
        "Can I change the shipping address after ordering?",
        "The product I want is out of stock.",
        "How do I apply a promo code?",
        "Is there a warranty on electronics?",
        "Can I exchange a product instead of returning it?",
        "My order status hasn't updated for days.",
        "How do I contact customer support?",
        "Can I place an order without creating an account?",
        "Why was my order cancelled?"

    ]

    print("Starting chatbot evaluation...")

    with open("eval/results.md", "w", encoding="utf-8") as file:

        # Write table header
        file.write("# Chatbot Evaluation Results\n\n")

        file.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        file.write("|--------|----------------|-----------------|----------|-----------------|-----------------|------------------|\n")

        for i, query in enumerate(queries, start=1):

            print(f"Processing Query {i}: {query}")

            # ZERO-SHOT PROMPT
            zero_prompt = zero_template.format(query=query)
            zero_response = query_ollama(zero_prompt)

            file.write(f"| {i} | {query} | Zero-Shot | {zero_response} |  |  |  |\n")

            # ONE-SHOT PROMPT
            one_prompt = one_template.format(query=query)
            one_response = query_ollama(one_prompt)

            file.write(f"| {i} | {query} | One-Shot | {one_response} |  |  |  |\n")

    print("Evaluation completed!")
    print("Results saved to eval/results.md")


if __name__ == "__main__":
    main()