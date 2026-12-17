from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Academic insight", layout="wide")
st.title("Class overview")
st.caption("Review attendance and coursework with faculty. Flags are prompts for review only.")
df = pd.read_csv(Path(__file__).with_name("phase2_ai_output.csv"),dtype={"student_id":str})
if df.empty:
    st.warning("No records to display.")
    st.stop()
subset=df
for field in ("class","semester","subject"):
    values=subset[field].dropna().unique()
    if not len(values):
        st.warning("No valid "+field+" values for this selection.")
        st.stop()
    subset=subset[subset[field]==st.sidebar.selectbox(field.title(),values)]
a,b,c=st.columns(3)
a.metric("Average attendance",f"{subset.attendance_pct.mean():.1f}%")
b.metric("At risk",subset.loc[subset.ai_prediction=="At Risk","student_id"].nunique())
c.metric("Students",subset.student_id.nunique())
st.subheader("Records for review")
st.dataframe(subset.loc[subset.ai_prediction!="Safe",["student_id","student_name","ai_prediction","risk_reason"]],hide_index=True)
ids=subset.dropna(subset=["student_id"]).drop_duplicates("student_id").set_index("student_id")
if not ids.empty:
    selected=st.selectbox("Student",ids.index.tolist(),format_func=lambda i:f"{ids.loc[i,'student_name']} ({i})")
    st.dataframe(subset.loc[subset.student_id==selected,["attendance_pct","internal_1","internal_2","assignment_delay","ai_prediction","risk_reason"]],hide_index=True)
