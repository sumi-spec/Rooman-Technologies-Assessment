from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
model=SentenceTransformer("all-MiniLM-L6-v2")
def calculate_score(jd,resume):
    a=model.encode([jd]); b=model.encode([resume])
    return round(cosine_similarity(a,b)[0][0]*100,2)
