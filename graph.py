import streamlit as st
import pandas as pd

st.title("📊 グラフ表示アプリ")

file = st.file_uploader("CSVファイルをアップロード", type=["csv"])

if file is not None:
    csv = pd.read_csv(file)

    st.write("### データプレビュー")
    st.dataframe(csv)

    columns = csv.columns.tolist()
    selected = st.selectbox("表示するカラムを選択", columns)

    st.write("### グラフ")
    st.line_chart(csv[selected])
