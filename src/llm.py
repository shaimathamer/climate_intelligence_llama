
import ollama
from retriever import retrieve_documents


def ask_climate_assistant(question):

    # 1. Retrieve relevant passages
    results = retrieve_documents(question)

    if not results:
        return "I could not find relevant information in the documents."

    # 2. Build the context
    context = ""

    for number, result in enumerate(results, start=1):

        context += f"""
        Source: {result['source']}
        Page: {result['page']}
        Content: {result['text']}
        """

    # 3. Give the context and question to Llama
    prompt = f"""
    You are a climate research assistant.

    Answer the question using ONLY the information
    provided in the context below.

    If the answer is not available in the context,
    clearly say that the report does not provide
    enough information.

    Include the source document and page number.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":

    print("CLIMATE INTELLIGENCE ASSISTANT")
    print("--------------------------------")

    while True:

        question = input("\nAsk a climate question (or type exit): ")

        if question.lower() == "exit":
            break

        answer = ask_climate_assistant(question)

        print("\nANSWER:")
        print(answer)
