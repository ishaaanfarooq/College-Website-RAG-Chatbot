from rag.retriever import retrieve
from rag.prompt import build_prompt
from rag.generator import generate_answer


def main():
    print("RAG Chatbot (type exit to quit)\n")

    while True:
        q = input("You: ")
        if q.lower() == "exit":
            break

        docs, _ = retrieve(q)
        prompt = build_prompt(docs, q)

        ans = generate_answer(prompt)

        print("\nBot:", ans, "\n")


if __name__ == "__main__":
    main()
