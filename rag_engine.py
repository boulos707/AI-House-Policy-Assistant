from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 5})

llm = OllamaLLM(model="llama3.2")

prompt = ChatPromptTemplate.from_template("""
You are a tax policy assistant.
Answer using ONLY the given context.
Do NOT do extra calculations or reasoning.
If the answer is not found, say "I don't know".

Context:
{context}

Question:
{question}
""")

chain = prompt | llm


def answer_policy(question):
    docs = retriever.invoke(question)
    context = "\n\n".join(d.page_content for d in docs)

    return chain.invoke({
        "context": context,
        "question": question
    })
