import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# FAQ Questions and Answers
faq_data = {
    "What is Python?":
    "Python is a programming language.",

    "What is Streamlit?":
    "Streamlit is used to build web applications in Python.",

    "How can I learn Python?":
    "You can learn Python by practicing regularly.",

    "What is machine learning?":
    "Machine learning enables computers to learn from data.",

    "What is AI?":
    "Artificial Intelligence is the simulation of human intelligence."
}

questions = list(faq_data.keys())

st.title("🤖 FAQ Chatbot")

user_question = st.text_input("Ask a question:")

if st.button("Get Answer"):

    if user_question.strip() == "":
        st.warning("Please enter a question.")

    else:

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(
            questions + [user_question]
        )

        similarity = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        )

        best_match_index = similarity.argmax()

        best_score = similarity[0][best_match_index]

        if best_score > 0.2:

            matched_question = questions[best_match_index]

            st.success(
                faq_data[matched_question]
            )

        else:

            st.error(
                "Sorry, I couldn't find an answer."
            )