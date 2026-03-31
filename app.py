
import streamlit as st
import numpy as np
import pandas as pd

INTERCEPT = 64.5828
SLOPE = 34.1505

st.set_page_config(page_title="LNG Arbitrage Sensitivity Simulator", layout="centered")
st.title("📈 LNG Arbitrage Sensitivity Simulator")

st.subheader("Arbitrage Inputs")
arb = st.slider("Arbitrage incentive", -2.0, 2.0, 0.0, 0.01)
season = st.slider("Seasonality adjustment (%)", -20.0, 20.0, 0.0, 0.5)

pacific = np.clip(INTERCEPT + SLOPE * arb + season, 0, 100)
atlantic = 100 - pacific

st.subheader("Results")
st.metric("Pacific Basin Share (%)", f"{pacific:.2f}%")
st.metric("Atlantic Basin Share (%)", f"{atlantic:.2f}%")

st.bar_chart(pd.DataFrame({"Pacific":[pacific], "Atlantic":[atlantic]}, index=["Flow"]))

st.write("Model based on regression Jan 2024–Mar 2026")
