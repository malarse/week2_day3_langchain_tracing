from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

llm = ChatOllama(
    model="qwen2.5:0.5b",
    temperature=0
)

prompts = [
    "Explain LangChain in one simple sentence.",
    "Explain LangSmith tracing in three simple points.",
    "Explain batch processing and stream processing with an example."
]

for i, prompt in enumerate(prompts, start=1):
    print(f"\n--- RUN {i} ---")
    print("PROMPT:", prompt)

    response = llm.invoke(prompt)

    print("ANSWER:", response.content)