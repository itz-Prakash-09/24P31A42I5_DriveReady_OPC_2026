# Day 5 - Memory and RAG

## Overview
Learned how AI agents remember conversations and retrieve information from business documents using Retrieval-Augmented Generation (RAG).

## Topics Covered

1. Three Types of Memory
   - Conversation Memory
   - Customer Memory
   - Knowledge

2. Conversation Memory
   - Checkpointer
   - Thread ID
   - InMemorySaver

3. Embeddings
   - Converting text into numerical vectors
   - Similarity between meanings

4. Vector Database
   - Introduction to ChromaDB
   - Storing and searching documents

5. Chunking
   - Splitting large documents into smaller pieces
   - Chunk size and overlap

6. RAG
   - Retrieval
   - Augmentation
   - Generation
   - Building a search_faq tool

## Practical Implementation

Built a Sweet Crumbs bakery agent with:
- Conversation memory using thread_id.
- FAQ storage using ChromaDB.
- Semantic search for business policies.
- RAG-based answers using retrieved information.
- Separate conversation threads for different customers.

## Technologies Used
- Python
- LangChain
- LangGraph
- Groq LLM
- ChromaDB
- Google Colab

## Key Learning
An AI agent can remember previous conversations and retrieve relevant information from external documents instead of relying only on its training data.
