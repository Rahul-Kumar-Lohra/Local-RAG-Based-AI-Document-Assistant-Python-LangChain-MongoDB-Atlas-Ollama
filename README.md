# rag_projects

The project demonstrates how to build a Generative AI application that can read PDF documents, convert their content into vector embeddings, store them in a vector database, retrieve relevant information, and use a locally running Large Language Model (LLM) to generate context-aware answers.

**1. Project overview**

**Local RAG-Based AI Document Assistant**
_Generative AI Project_
An intelligent document assistant that allows users to ask natural-language questions about PDF documents and retrieve relevant answers using semantic search and a locally hosted LLM.

<img width="2880" height="1574" alt="how-rag-works" src="https://github.com/user-attachments/assets/a1f41982-0bb1-449f-b042-2df4ced252fe" />

**Technology stack**
Python, LangChain, MongoDB Atlas, Vector Search, Ollama, Qwen 2.5:3B, Nomic Embeddings, Streamlit, PyPDF

**2. What problem does this project solve?**

Traditional LLMs generate responses based on their training data. They do not automatically know the contents of your private documents, company policies, operational manuals, or internal PDFs.

Your application addresses this problem by connecting an LLM to an external knowledge source.

For example, suppose an organisation has a 100-page HR policy document. Instead of manually searching through the document, a user can ask:
- How many privilege leaves are available?
- What is the paternity leave policy?
- How many public holidays are provided?
- What is the maximum leave carry-forward limit?
The RAG application retrieves relevant information from the uploaded document and provides it to the LLM as context for generating an answer.

This reduces dependence on the LLM's general knowledge and makes responses more relevant to the supplied documents.

**3. Technologies used and their roles**

| Technology | Purpose in the project |
|:-----------|:-----------------------|
|  Python | Core application development |
|LangChain |	Document loading and RAG workflow integration |
|PyPDFLoader	|Extracting text from PDF documents|
|Nomic Embed Text	|Converting text into numerical vector embeddings|
|MongoDB Atlas	|Storing document chunks and embeddings|
|MongoDB Atlas Vector Search|	Finding semantically relevant document chunks|
|Ollama	|Running the LLM locally|
|Qwen 2.5:3B|	Generating natural-language answers|
|Streamlit	|User interface for interacting with the application|


**Why these technologies?**

An important feature of your project is that it uses a locally hosted LLM through Ollama rather than depending entirely on paid cloud-based LLM APIs. This makes it a useful learning implementation of an open-source-oriented GenAI architecture.

**4. How your RAG project works – complete architecture**

Your application follows a typical RAG pipeline with two major processes.

***A. Document ingestion pipeline***

**1. PDF document upload:** The user provides a PDF document containing information such as company policies, manuals or business documents.

**2. Text extraction:** LangChain's PyPDFLoader extracts textual content from the PDF, along with page metadata.

**3. Text chunking:** The extracted text is divided into smaller chunks using a text splitter. 
   
   Your configured settings:
   - Chunk size: 500 characters
   - Chunk overlap: 100 characters

**4. Embedding generation:** The Nomic Embed Text model converts each text chunk into a numerical vector representing its semantic meaning.

**5. Vector database storage:** The text chunks, metadata and embeddings are stored in MongoDB Atlas.

***B. Question answering pipeline***

**1. User query:**   The user asks a question in natural language.

**2. Query embedding:**   The same embedding model converts the question into a vector.

**3. Semantic retrieval:**  MongoDB Atlas Vector Search searches for document chunks that are semantically similar to the question.

**4. Context preparation:**   The retrieved document chunks are supplied as context to the language model.

**5. LLM response generation:**   Ollama runs Qwen 2.5:3B locally and generates a response using the retrieved context.

**6. Answer presentation:**   The generated response is returned to the user through the application interface.

**Overall architecture**

```mermaid
flowchrt TD
A[PDF Documents] --> B[PyPDFLoader + Text Chunking] -->  C[Nomic Embedding Model] --> D[MongoDB Atlas Vector Database] --> E[Semantic Retrieval] --> F[Ollama – Qwen 2.5:3B] --> G[Context-Aware AI Answer]
```


