# AI Life Mentor Capabilities

This document outlines the enhanced features of the Emotion Chatbot after the recent refactor.

## 🚀 New Features

- **Crisis Detection**
  - Queries containing terms such as `suicide`, `kill myself`, or `end my life` are intercepted immediately.
  - Users are shown an emergency message instead of invoking the LLM.

- **Domain Classification**
  - Every user input is passed to the LLM, which returns one of six categories:
    `finance`, `mindset`, `productivity`, `psychology`, `relationships`, or `trauma`.
  - The category determines which vector store is loaded for retrieval.

- **Emotion Detection**
  - The LLM is also asked to detect the emotional tone of the input, returning one of:
    `calm`, `stressed`, `anxious`, `depressed`, `angry`, `hopeless`, or `confused`.

- **Domain-Specific Retrieval**
  - Six separate Chroma indexes live under `vectorstores/<domain>`, built from PDFs in the
    corresponding `data/<domain>` folder.
  - Embeddings use `nomic-embed-text` via `OllamaEmbeddings`.

- **Structured Prompting**
  - A master prompt generator (`build_prompt`) supplies the LLM with the user query, detected
    category and emotion, plus retrieved context.
  - The model is asked to respond with:
    1. Emotional validation
    2. Core issue explanation with frameworks
    3. Practical action plan
    4. Reflection question
    5. Confidence score (0–100%)
  - The output discourages toxic positivity and emphasizes realistic guidance.

- **Core LLM Update**
  - Utilizes `ChatOllama` for inference; the exact model is picked from available local Ollama models.
    By default it will use `llama3.1:8b`, but you can override it via the `OLLAMA_MODEL`
    environment variable (e.g. `qwen3:14b` or `gemma2:latest`).  A low temperature
    (0.3) ensures structured, deterministic reasoning.

## 🛠 Implementation Notes

- `store_index.py` now loops through all six domains and creates separate Chroma stores.
- `src/ollama_llm.py` exports a `get_llm()` factory for accessing the chat model.
- `src/helper.py` contains `classify_category` and `detect_emotion` helpers.
- `app.py` orchestrates safety checks, classification, retrieval, and final prompt composition.

## ✅ Result
The system has evolved from a generic RAG bot into a **true AI Life Mentor** that understands user intent, emotional state, and domain context, and generates structured, supportive responses.

- **Updated Frontend**
  - The chat UI now follows an OpenWebUI‑inspired design with a clean message pane and fixed input area.
  - HTML/CSS are minimal and leverage the Open Props design token library for consistent theming.
