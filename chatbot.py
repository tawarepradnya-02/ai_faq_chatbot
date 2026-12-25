
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# FAQ Database
faq_data = {
    "What is Python?": "Python is a high-level programming language used for web development, automation, AI and Data Science.",

    "What is Data Science?": "Data Science is the process of collecting, analyzing and interpreting data to discover useful insights.",

    "What is Artificial Intelligence?": "Artificial Intelligence (AI) is a technology that enables machines to perform tasks that normally require human intelligence.",

    "What is Machine Learning?": "Machine Learning is a branch of AI that allows computers to learn from data and improve their performance.",

    "What is Pandas?": "Pandas is a Python library used for data manipulation and data analysis.",

    "What is NumPy?": "NumPy is a Python library used for numerical calculations and working with arrays.",

    "What is SQL?": "SQL stands for Structured Query Language. It is used to manage and retrieve data from databases.",

    "What is Data Visualization?": "Data Visualization means presenting data using charts, graphs and visual elements.",

    "What is Power BI?": "Power BI is a Microsoft tool used to analyze data and create interactive dashboards.",

    "What is Deep Learning?": "Deep Learning is a subset of Machine Learning that uses neural networks to learn complex patterns."
}

questions = list(faq_data.keys())
answers = list(faq_data.values())

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):

    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match = similarity.argmax()
    confidence = similarity[0][best_match]

    if confidence < 0.25:
        return "Sorry, I couldn't find a relevant answer. Please try asking another question."

    return answers[best_match]
