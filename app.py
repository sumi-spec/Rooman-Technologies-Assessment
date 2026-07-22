import streamlit as st
import pandas as pd
from parser import extract_pdf_text
from scorer import calculate_score

st.title("Resume Screening Agent")
jd=st.text_area("Job Description")
files=st.file_uploader("Upload PDF resumes",type="pdf",accept_multiple_files=True)
if st.button("Evaluate"):
    rows=[]
    for f in files or []:
        txt=extract_pdf_text(f)
        s=calculate_score(jd,txt)
        reason="Excellent" if s>85 else "Good" if s>70 else "Low"
        rows.append({"Candidate":f.name,"Score":s,"Reason":reason})
    df=pd.DataFrame(rows).sort_values("Score",ascending=False)
    st.dataframe(df)
    df.to_csv("outputs/ranking.csv",index=False)
    df.to_json("outputs/ranking.json",orient="records",indent=2)
