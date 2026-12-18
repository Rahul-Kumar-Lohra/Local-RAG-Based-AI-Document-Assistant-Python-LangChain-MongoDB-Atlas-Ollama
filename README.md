# rag_projects

The project demonstrates how to build a Generative AI application that can read PDF documents, convert their content into vector embeddings, store them in a vector database, retrieve relevant information, and use a locally running Large Language Model (LLM) to generate context-aware answers.

**1. Project overview**

**Local RAG-Based AI Document Assistant**
_Generative AI Project_
An intelligent document assistant that allows users to ask natural-language questions about PDF documents and retrieve relevant answers using semantic search and a locally hosted LLM.

<img width="2880" height="1574" alt="how-rag-works" src="https://github.com/user-attachments/assets/a1f41982-0bb1-449f-b042-2df4ced252fe" />

**Technology stack**
Python, LangChain, MongoDB Atlas, Vector Search, Ollama, Qwen 2.5:3B, Nomic Embeddings, Streamlit, PyPDF

**Overall architecture**

```mermaid
flowchart TD
    A[PDF Documents] --> B[PyPDFLoader + Text Chunking]
    B --> C[Nomic Embedding Model]
    C --> D[MongoDB Atlas Vector Database]
    D --> E[Semantic Retrieval]
    E --> F[Ollama - Qwen 2.5:3B]
    F --> G[Context-Aware AI Answer]
```
# Local RAG-Based AI Document Assistant

### Retrieval-Augmented Generation (RAG) | Generative AI | Local LLM | Semantic Search

An AI-powered document question-answering application built using **Python, LangChain, MongoDB Atlas Vector Search, Ollama, and Qwen 2.5:3B**.

This project implements a Retrieval-Augmented Generation (RAG) pipeline that enables users to extract knowledge from PDF documents and ask questions in natural language. Instead of relying exclusively on the LLM's pre-trained knowledge, the application retrieves relevant information from the uploaded documents and uses that information as contextual input to generate responses.

The application uses a locally hosted LLM through Ollama and Nomic embeddings for semantic document retrieval.

---

## 1. Project Objectives

The primary objective is to develop a document-based AI assistant capable of understanding and answering questions using information contained in external PDF documents.

Key objectives:

- Build an end-to-end Retrieval-Augmented Generation (RAG) pipeline.
- Extract and process textual information from PDF documents.
- Implement intelligent text chunking and overlapping.
- Generate vector embeddings using Nomic Embed Text.
- Store document chunks and embeddings in MongoDB Atlas.
- Implement semantic search using MongoDB Atlas Vector Search.
- Integrate a locally hosted LLM using Ollama.
- Generate context-aware responses using Qwen 2.5:3B.
- Minimize dependence on paid external LLM APIs.

## 2. Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline and document processing |
| PyPDFLoader | PDF text extraction |
| MongoDB Atlas | Document and vector storage |
| MongoDB Atlas Vector Search | Semantic similarity retrieval |
| Nomic Embed Text | Text embedding generation |
| Ollama | Local LLM execution |
| Qwen 2.5:3B | Context-aware response generation |
| Streamlit | Application interface |

## 3. System Architecture

The application follows two primary workflows:

### A. Document Ingestion Pipeline

1. **PDF Loading:** Load PDF documents using LangChain's PyPDFLoader.
2. **Text Extraction:** Extract textual content and associated page metadata.
3. **Text Chunking:** Divide extracted content into smaller manageable chunks.
4. **Embedding Generation:** Convert each chunk into a numerical vector using Nomic Embed Text.
5. **Vector Storage:** Store the document chunks, metadata, and embeddings in MongoDB Atlas.

### B. Retrieval and Answer Generation Pipeline

1. **User Query:** Accept a natural-language question.
2. **Query Embedding:** Convert the question into a vector using the same embedding model.
3. **Semantic Search:** Search MongoDB Atlas Vector Search for relevant document chunks.
4. **Context Retrieval:** Retrieve the most relevant information from the stored documents.
5. **Prompt Construction:** Prepare the retrieved information as context for the LLM.
6. **Response Generation:** Send the contextual prompt to Qwen 2.5:3B through Ollama.
7. **Answer Delivery:** Return the generated response to the user.

## 4. Document Processing Configuration

The current document processing configuration uses:

- **Document Loader:** PyPDFLoader
- **Chunk Size:** 500 characters
- **Chunk Overlap:** 100 characters
- **Embedding Model:** nomic-embed-text
- **Vector Database:** MongoDB Atlas
- **LLM:** Qwen 2.5:3B
- **LLM Runtime:** Ollama

Chunk overlap helps preserve contextual continuity between consecutive text segments and reduces the possibility of losing important information at chunk boundaries.

## 5. How RAG Works in This Project

Retrieval-Augmented Generation combines information retrieval with Large Language Model generation.

Unlike a traditional chatbot that generates answers based only on its pre-trained knowledge, a RAG application first searches an external knowledge base.

For example:

**User Question:**
"What is the paternity leave policy?"

**Retrieval Process:**
- The question is converted into a vector embedding.
- MongoDB Atlas searches for semantically relevant document chunks.
- Relevant policy information is retrieved.
- The retrieved information is passed to Qwen 2.5:3B as context.

**Generated Response:**
The LLM generates a natural-language answer based on the retrieved document information.

This architecture makes the application suitable for working with private organizational documents, HR policies, technical manuals, business documentation, and logistics-related knowledge bases.

## 6. Database Configuration

The project uses MongoDB Atlas as its vector database.

Current database configuration:

- **Database Name:** rag_database
- **Collection Name:** documents
- **Database:** MongoDB Atlas
- **Search Mechanism:** MongoDB Atlas Vector Search

The collection stores document information and vector embeddings to support semantic retrieval.

A MongoDB Atlas Vector Search index must be configured to match the embedding field and dimensionality of the selected embedding model.

## 7. Local LLM Integration

The application uses Ollama to run the language model locally.

**Selected Model:** Qwen 2.5:3B

Benefits of using a locally hosted LLM:

- No mandatory dependence on paid cloud LLM APIs.
- Greater control over model execution.
- Ability to experiment with open-source language models.
- Reduced need to transmit private document content to external LLM providers.

The embedding model and generation model serve different purposes:

- Nomic Embed Text: Converts text into vector representations.
- Qwen 2.5:3B: Understands retrieved context and generates natural-language responses.

## 8. Project Implementation

The project includes the following implementation areas:

- MongoDB Atlas database connectivity.
- Database connection testing.
- PDF loading and text extraction.
- Document chunking and overlapping.
- Embedding generation.
- Document and embedding storage.
- Modular PDF ingestion using an `ingest_pdf()` function.
- Local Ollama model configuration.
- Streamlit-based application execution.

A test document, `Leave-and-Holiday-Policy.pdf`, was successfully processed. The five-page PDF generated 23 document chunks using the configured text splitting settings.

## 9. Installation and Setup

### Prerequisites

- Python
- MongoDB Atlas account
- Ollama installed locally
- Git
- Required Python dependencies

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Ollama

Install Ollama and download the required models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

### Step 5: Configure MongoDB Atlas

1. Create a MongoDB Atlas cluster.
2. Configure database access credentials.
3. Configure network access.
4. Create the database `rag_database`.
5. Create the collection `documents`.
6. Configure a Vector Search index matching the application's embedding schema.

### Step 6: Configure environment variables

Create a `.env` file in the project root.

```env
MONGO_URI=your_mongodb_atlas_connection_string
DATABASE_NAME=rag_database
COLLECTION_NAME=documents
EMBEDDING_MODEL=nomic-embed-text
```

Keep credentials and sensitive configuration out of GitHub. Add `.env` to `.gitignore`.

### Step 7: Run the application

```bash
streamlit run app.py
```

The application should start in your browser when the application and its required services are configured correctly.

## 10. Potential Applications

The architecture can be extended for:

- HR policy assistants.
- Employee handbook question-answering.
- Logistics and supply chain documentation.
- Technical documentation assistants.
- Company knowledge management systems.
- Educational document assistants.
- Business process and operational manuals.

## 11. Future Enhancements

The following are potential development enhancements, not claims about the current implementation:

- Multiple PDF document management.
- Improved document retrieval and ranking.
- Source document and page references in answers.
- Chat history and conversational memory.
- Improved hallucination control.
- Document deletion and re-indexing.
- Support for DOCX, TXT, and other file formats.
- Advanced Streamlit interface.
- FastAPI backend integration.
- Docker-based deployment.
- Logistics-specific AI assistant capabilities.

## 12. Learning Outcomes

Through this project, I explored and implemented important concepts in Generative AI and Retrieval-Augmented Generation:

- Understanding RAG architecture.
- Working with locally hosted Large Language Models.
- Document loading and preprocessing.
- Text chunking and overlap strategies.
- Vector embeddings and semantic search.
- MongoDB Atlas Vector Search.
- LangChain integration.
- Local LLM integration using Ollama.
- Python application modularization.
- Building a document-based AI assistant.

## 13. Author

Developed as a hands-on Generative AI engineering project to explore practical applications of Large Language Models, vector databases, semantic retrieval, and Retrieval-Augmented Generation.

**Technologies:** Python | LangChain | MongoDB Atlas | Ollama | Qwen 2.5:3B | Nomic Embeddings | Streamlit

---

*This project is an evolving implementation of a local RAG-based document assistant, with a broader goal of developing an AI-powered Logistics Assistant.*
