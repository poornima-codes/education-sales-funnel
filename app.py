import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Education Sales Funnel", page_icon="📈", layout="wide")
st.title("Education Sales Funnel & Conversion Analytics")
st.caption("Track how enquiries progress through contact, counselling, applications and admissions.")
df = pd.read_csv("funnel_data.csv", parse_dates=["Enquiry Date"])
st.info("This repository uses fictional demonstration records. Replace them with authorised, anonymised CRM exports for real analysis.")
with st.sidebar:
    programs = st.multiselect("Program", sorted(df["Program"].unique()), default=sorted(df["Program"].unique()))
    sources = st.multiselect("Lead source", sorted(df["Lead Source"].unique()), default=sorted(df["Lead Source"].unique()))
    date_range = st.date_input("Enquiry date range", (df["Enquiry Date"].min().date(), df["Enquiry Date"].max().date()))
if len(date_range) == 2:
    start, end = date_range
    f = df[df["Program"].isin(programs) & df["Lead Source"].isin(sources) & df["Enquiry Date"].dt.date.between(start, end)]
else:
    f = df.iloc[0:0]
total = len(f)
contacted, counselled, applied, admitted = [int(f[col].sum()) for col in ["Contacted","Counselled","Applied","Admitted"]]
def pct(n,d): return f"{n/d:.1%}" if d else "—"
a,b,c,d = st.columns(4)
a.metric("Enquiries", total)
b.metric("Contact rate", pct(contacted,total))
c.metric("Application rate from counselling", pct(applied,counselled))
d.metric("Enquiry-to-admission", pct(admitted,total))
funnel = pd.DataFrame({"Stage":["Enquiry","Contacted","Counselled","Applied","Admitted"],"Leads":[total,contacted,counselled,applied,admitted]})
st.subheader("Admissions funnel")
st.plotly_chart(px.funnel(funnel, x="Leads", y="Stage"), use_container_width=True)
left,right = st.columns(2)
with left:
    by_source = f.groupby("Lead Source", as_index=False)["Admitted"].sum() if total else pd.DataFrame(columns=["Lead Source","Admitted"])
    st.subheader("Admissions by source")
    st.plotly_chart(px.bar(by_source, x="Lead Source", y="Admitted"), use_container_width=True)
with right:
    by_program = f.groupby("Program", as_index=False).size() if total else pd.DataFrame(columns=["Program","size"])
    st.subheader("Enquiries by program")
    st.plotly_chart(px.bar(by_program, x="Program", y="size"), use_container_width=True)
st.subheader("Stage conversion")
st.dataframe(pd.DataFrame({"Transition":["Enquiry → Contacted","Contacted → Counselled","Counselled → Applied","Applied → Admitted"],"Conversion":[pct(contacted,total),pct(counselled,contacted),pct(applied,counselled),pct(admitted,applied)]}), use_container_width=True, hide_index=True)
st.subheader("Filtered records")
st.dataframe(f, use_container_width=True, hide_index=True)
st.download_button("Download filtered data", f.to_csv(index=False).encode(), "funnel_filtered.csv", "text/csv")
