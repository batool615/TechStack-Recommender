
import os
import pandas as pd
import streamlit as st
from recommender import RecommendationEngine
from history import save_history

st.set_page_config(page_title="Recommendation",page_icon="🤖",layout="wide")
st.markdown("""<style>.stButton>button{width:100%;background:#4CAF50;color:white;height:50px;border-radius:10px;}</style>""",unsafe_allow_html=True)

engine=RecommendationEngine("raw_skills.csv")
menu=st.sidebar.radio("Navigation",["Home","Search History","About"])

if menu=="Home":
    st.title("Tech Stack Recommendation System")
    skills=st.multiselect("Select your skills",engine.all_skills())
    if st.button("Recommend"):
        if not skills:
            st.warning("Select at least one skill.")
        else:
            res=engine.recommend(skills)
            for _,r in res.iterrows():
                st.subheader(r["Role"])
                p=int(r["Similarity"]*100)
                st.progress(max(p,0)/100)
                st.metric("Match",f"{p}%")
                st.info(r["Skills"])
                save_history(", ".join(skills),r["Role"])
                st.divider()

elif menu=="Search History":
    st.title("Search History")
    f="data/search_history.csv"
    if os.path.exists(f):
        st.dataframe(pd.read_csv(f),use_container_width=True)
    else:
        st.info("No searches yet.")

else:
    st.title("About")
    st.write("Content-Based Recommendation System using TF-IDF and Cosine Similarity built with Streamlit.")
