# Evidence‑Based AI Life Mentor — Domain‑Routed RAG

A local, privacy‑focused Retrieval‑Augmented Generation (RAG) system that functions as an evidence‑based AI life mentor. The system routes queries to domain‑specific vector stores, detects emotional tone, enforces structured guidance templates, and provides safety escalation for crisis situations.

> **Note:** this repository is intended to be self-contained. GitHub-specific configuration files (e.g. `.gitignore`) have been removed, and an `environment.yml` is provided for easy environment reproduction.

---

**Core idea**

This project produces structured, actionable guidance rather than casual conversation. It:

- Classifies each user query into a single domain (finance, productivity, psychology, relationships, trauma, mindset).
- Detects the user's emotional tone (anxious, depressed, angry, confused, hopeless, stressed, calm).
- Loads only the relevant domain's vectorstore to perform retrieval (reduces retrieval noise).
- Uses retrieved, curated knowledge chunks to ground responses in evidence and frameworks (CBT, ACT, habit science, behavioral finance, attachment theory, etc.).
- Returns a structured response with: emotional validation, issue explanation, step‑by‑step action plan, reflection question, and a confidence score.
- Immediately escalates to crisis messaging for explicit self‑harm intent.

---

**Why this is different**

- Domain‑separated vectorstores prevent cross‑domain retrieval noise.
- Classification + emotional detection shapes retrieval and tone.
- Structured master prompt enforces consistent, actionable output.
- Operates locally with Ollama LLM and Chroma vectorstores for privacy and offline capability.

---

System Architecture (high level)

1. Knowledge Base (curated books / PDFs)
   - Documents are grouped into domain folders under `data/` (e.g. `data/finance`, `data/psychology`).
   - `store_index.py` builds one Chroma vectorstore per domain using the configured embedding function.

2. Domain Routing Layer
   - A lightweight classifier (`classify_category`) routes a query to one domain.
   - The app only loads that domain's vectorstore for retrieval.

3. Emotional Tone Detection
   - `detect_emotion` uses the local LLM to identify tone and adapt the framing of the response.

4. RAG + LLM
   - Retrieve relevant chunks from the selected domain's Chroma store.
   - Build a constrained prompt (`src/prompt.py`) that asks for a 5‑part, evidence‑based reply.
   - Invoke local Ollama model (`ChatOllama` wrapper) to generate the final response.

5. Safety Layer
   - `check_crisis` scans for explicit crisis phrases and returns emergency messaging immediately.

---

Project contents (important files)

- `app.py` — Flask app; receives messages, checks safety, classifies category, detects emotion, retrieves docs, builds prompt, and returns the LLM output.
- `store_index.py` — Builds Chroma vectorstores for each domain from PDFs in `data/<domain>`.
- `src/helper.py` — Document loaders, text splitters, `classify_category`, `detect_emotion`, and utility helpers.
- `src/ollama_llm.py` — `get_llm()` factory returning a `ChatOllama` instance; model chosen via `OLLAMA_MODEL` env var or sensible default.
- `src/prompt.py` — `build_prompt()` enforces structured response format and instructs the LLM to avoid irrelevant questions and toxic positivity.
- `templates/chat.html`, `static/style.css` — Minimal OpenWebUI‑inspired frontend for testing.
- `vectorstores/` — Directory created by `store_index.py` containing per‑domain Chroma stores.


---

Design & safety notes

- The system is intentionally conservative: the prompt discourages follow‑up questions unless strictly necessary, and enforces actionable outputs.
- Crisis detection is keyword‑based; for production use integrate a robust detection model and human escalation workflows.
- The LLM output includes a confidence score — treat this as an advisory estimate, not a formal certainty metric.

---

Customization & extension

- Add or update PDFs under `data/<domain>` and re-run `python store_index.py` to refresh indexes.
- Swap embedding models or LLMs by updating `store_index.py` and `src/ollama_llm.py` respectively.
- Add logging in `app.py` to persist conversation histories, classifications, and retrieved context for offline review.
- Consider adding rate limiting and authentication for multi‑user production deployments.

---

Contributing

This project is a starting template for building a domain‑aware life mentor RAG assistant. Contributions that improve safety, testing, or evidence‑grounded prompt design are welcome.

---

License

See `LICENSE` in the repository root.
