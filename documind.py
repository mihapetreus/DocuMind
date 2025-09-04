# --- DocuMind v2: Your Interactive Document Intelligence ---

# We need a new tool, 'os', to check if files or directories exist.
import os
from langchain_community.llms import Ollama
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader

# --- SETUP PHASE ---

# Define the path for our persistent vector store
DB_FAISS_PATH = 'vectorstore/'

# Function to create and save the vector store
def create_vector_store():
    print("Creating a new vector store...")
    # Load the documents from your personal library
    print("DocuMind is reading your documents...")
    loader = DirectoryLoader('documents/', glob="**/*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()

    # Split the documents into smaller, digestible chunks
    print("Breaking down documents into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    texts = text_splitter.split_documents(documents)

    # Create the embeddings
    print("Creating embeddings for the chunks...")
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

    # Create the vector store from the chunks and save it to disk
    print("Saving the vector store to disk...")
    vectorstore = FAISS.from_documents(texts, embeddings)
    vectorstore.save_local(DB_FAISS_PATH)
    print(f"Vector store saved at {DB_FAISS_PATH}")
    return vectorstore

# --- Main Application Logic ---

# Check if the vector store already exists.
# THIS BLOCK MUST HAVE ZERO INDENTATION
if os.path.exists(DB_FAISS_PATH):
    # This line MUST be indented (e.g., 4 spaces)
    print("Loading existing vector store from disk...")
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
else:
    # This line MUST be indented (e.g., 4 spaces)
    vectorstore = create_vector_store()

# Initialize the "brain" of DocuMind (the LLM)
# THIS BLOCK MUST HAVE ZERO INDENTATION
llm = Ollama(model="tinyllama")

# Create the RAG chain that connects the brain and the memory
qa_chain = RetrievalQA.from_chain_type(
    llm,
    retriever=vectorstore.as_retriever()
)

# --- INTERACTIVE CHAT LOOP ---
# THIS BLOCK MUST HAVE ZERO INDENTATION
print("\n--- DocuMind is ready. Ask your questions! ---")
print("Type 'exit' to quit.")

while True:
    # This line MUST be indented (e.g., 4 spaces)
    question = input("\nAsk DocuMind: ")

    # This 'if' block MUST be indented
    if question.lower() == 'exit':
        # This line MUST be indented further
        print("Goodbye!")
        break

    # These lines MUST be indented to match the 'if' above
    print("DocuMind is thinking...")
    result = qa_chain.invoke({"query": question})

    print("\n--- DocuMind's Answer ---")
    print(result["result"])
    print("-------------------------")
