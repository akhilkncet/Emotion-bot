from flask import Flask, render_template, request
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from src.ollama_llm import get_llm
from src.helper import classify_category, detect_emotion
from src.prompt import build_prompt
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

# embedding function (uses local Ollama embedding model)
embedding = OllamaEmbeddings(model="nomic-embed-text")


def load_vectorstore(category: str) -> Chroma:
    path = os.path.join("vectorstores", category)
    return Chroma(persist_directory=path, embedding_function=embedding)


def check_crisis(query: str) -> bool:
    crisis_words = ["suicide", "kill myself", "end my life"]
    q = (query or "").lower()
    return any(word in q for word in crisis_words)


@app.route("/")
def index():
    return render_template('chat.html')


@app.route("/get", methods=["POST"])
def chat():
    user_input = request.form.get("msg", "").strip()
    if not user_input:
        return ""

    if check_crisis(user_input):
        return "If you're in immediate danger, please contact local emergency services or a mental health professional."

    llm = get_llm()

    # classification + emotion
    category = classify_category(llm, user_input)
    emotion = detect_emotion(llm, user_input)

    # normalize category
    allowed = {"finance", "mindset", "productivity", "psychology", "relationships", "trauma"}
    if category not in allowed:
        category = "mindset"

    db = load_vectorstore(category)
    retriever = db.as_retriever()
    docs = retriever.get_relevant_documents(user_input)
    context = "\n".join([d.page_content for d in docs])

    final_prompt = build_prompt(user_input, category, emotion, context)
    response = llm.invoke(final_prompt)
    answer = getattr(response, "content", response)
    return str(answer)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
