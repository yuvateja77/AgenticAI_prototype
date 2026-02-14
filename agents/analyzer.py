# Agent 2: Analyze logs using RAG + LLM
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

def build_rag():
    # Load knowledge documents
    loader1 = TextLoader("knowledge/telecom_errors.txt")
    loader2 = TextLoader("knowledge/5g_core_failures.txt")
    loader3 = TextLoader("knowledge/ue_errors.txt")

    documents = loader1.load() + loader2.load() + loader3.load()

    # Split docs into chunks
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    # Build embeddings and vectorstore
    embeddings = HuggingFaceEmbeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    retriever = vectorstore.as_retriever()

    # LLM
    llm = ChatOpenAI(model="gpt-4o-mini")

    return retriever, llm

def analyze_logs(log_text):
    retriever, llm = build_rag()

    # Retrieve relevant context
    relevant_docs = retriever.invoke(log_text)
    context = "\n\n".join(doc.page_content for doc in relevant_docs)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "Use the following knowledge base to analyze telecom logs. If the context does not contain relevant information, say so."),
        ("human", """Context from knowledge base:
{context}

Analyze the following telecom log:
{query}

Provide:
1. Probable root cause
2. Suggested resolution
3. Confidence level"""),
    ])

    chain = prompt | llm
    response = chain.invoke({"context": context, "query": log_text})
    return response.content
