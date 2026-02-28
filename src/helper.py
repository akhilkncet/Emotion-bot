

def classify_category(llm, query):
    prompt = f"""
    Classify the user's issue into one category:

    finance
    productivity
    psychology
    trauma
    relationships
    mindset

    User query: {query}

    Return only the category name.
    """

    response = llm.invoke(prompt)
    return response.content.strip().lower()


def detect_emotion(llm, query):
    prompt = f"""
    Identify emotional tone:

    calm
    stressed
    anxious
    depressed
    angry
    hopeless
    confused

    User query: {query}

    Return only one word.
    """

    response = llm.invoke(prompt)
    return response.content.strip().lower()
