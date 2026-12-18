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
