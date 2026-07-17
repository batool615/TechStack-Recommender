import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocessing import clean_text

class RecommendationEngine:
    def __init__(self,path):
        self.df=pd.read_csv(path)
        self.df["Skills"]=self.df["Skills"].apply(clean_text)
        self.vec=TfidfVectorizer()
        self.mat=self.vec.fit_transform(self.df["Skills"])
    def all_skills(self):
        s=sorted({w for row in self.df["Skills"] for w in row.split()})
        return s
    def recommend(self,skills):
        user=clean_text(" ".join(skills))
        u=self.vec.transform([user])
        sims=cosine_similarity(u,self.mat).flatten()
        out=self.df.copy()
        out["Similarity"]=sims
        return out.sort_values("Similarity",ascending=False).head(3)
