import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_jobs(resume_text):

    jobs = pd.read_csv("data/job_roles.csv")

    corpus = [resume_text] + jobs["Skills"].tolist()

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(corpus)

    similarity = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    jobs["Match Score"] = (similarity * 100).round(2)

    return jobs.sort_values(by="Match Score", ascending=False)