import sys
import logging
import os.path  # <-- New import to check if files exist

from llama_index.core import (
    SimpleDirectoryReader, 
    VectorStoreIndex, 
    Settings,
    StorageContext,             # <-- New import
    load_index_from_storage   # <-- New import
)
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.ollama import Ollama

# Define the folder where the index will be saved
PERSIST_DIR = "./storage"

# Set up logging
logging.basicConfig(stream=sys.stdout, level=logging.INFO)
logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))

def load_documents():
    """Loads documents from the 'data' directory."""
    print("Starting to load documents from the 'data' folder...")
    reader = SimpleDirectoryReader(input_dir="./data", recursive=True)
    docs = reader.load_data()
    print(f"Successfully loaded {len(docs)} document(s).")
    return docs

def get_or_create_index():
    """Loads the index from storage if it exists, otherwise creates it."""
    
    # --- Set up the models (this is needed for both loading and creating) ---
    print("Setting up the local embedding model...")
    Settings.embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5"
    )
    print("Setting up the local LLM (Ollama)...")
    Settings.llm = Ollama(model="llama3", request_timeout=360.0)
    # -------------------------------------------------------------------

    # Check if the storage folder already exists
    if not os.path.exists(PERSIST_DIR):
        print(f"No existing index found in '{PERSIST_DIR}'. Creating a new one...")
        
        # Load the documents
        documents = load_documents()
        
        # Create the index
        print("Starting to create the index...")
        index = VectorStoreIndex.from_documents(documents)
        
        # Save the index to disk
        print(f"Saving index to '{PERSIST_DIR}'...")
        index.storage_context.persist(persist_dir=PERSIST_DIR)
        print("Index created and saved.")
    
    else:
        # This is the FAST path: Load the index from disk
        print(f"Loading existing index from '{PERSIST_DIR}'...")
        storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
        index = load_index_from_storage(storage_context)
        print("Index loaded successfully.")
    
    return index

def start_query_engine(index):
    """Starts an interactive query engine to chat with your documents."""
    
    # Create a query engine from the index
    query_engine = index.as_query_engine()
    
    print("-----------------------------------------------------")
    print("✅ Chatbot is ready! Ask questions about your notes.")
    print("   Type 'exit' to quit.")
    print("-----------------------------------------------------")

    # Start an infinite loop to ask for questions
    while True:
        try:
            query_text = input("Question: ")
            if query_text.lower().strip() == 'exit':
                break
            
            print("Thinking...")
            # Query the engine
            response = query_engine.query(query_text)
            
            # Print the response
            print(f"\nAnswer: {response}\n")
        
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            break

# --- Main execution ---
if __name__ == "__main__":
    # Make sure Ollama app is running before you start!
    
    # This one function now loads OR creates the index
    index = get_or_create_index() 
    
    start_query_engine(index) # Start the chat loop
    
    print("Chatbot session ended. Goodbye!")