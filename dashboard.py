import streamlit as st
import pandas as pd
import plotly.express as px
import boto3
from botocore.client import Config
import io

# --- 1. SETUP & STYLE ---
st.set_page_config(page_title="Smart City Analytics", layout="wide", page_icon="🚦")
st.title("🚦 Smart City Traffic & Weather Dashboard")
st.markdown("### 📊 Big Data Pipeline Results: Silver & Gold Layers")

# --- 2. MINIO CONNECTION FUNCTION ---
@st.cache_data(ttl=60)  # Add cache clearing every 60s to ensure fresh data
def load_data(bucket, filename, file_type="csv"):
    s3 = boto3.client('s3',
                      endpoint_url='http://localhost:9000',
                      aws_access_key_id='minioadmin',
                      aws_secret_access_key='minioadmin',
                      config=Config(signature_version='s3v4'))
    try:
        obj = s3.get_object(Bucket=bucket, Key=filename)
        data = obj['Body'].read()
        if file_type == "parquet":
            return pd.read_parquet(io.BytesIO(data))
        else:
            return pd.read_csv(io.BytesIO(data))
    except Exception as e:
        # Don't show error immediately on startup if files are missing, just return empty
        return pd.DataFrame()

# --- 3. LOAD DATA ---
sim_results = load_data("gold", "simulation_results.csv", "csv")
factor_loadings = load_data("gold", "factor_loadings.csv", "csv")
weather_clean = load_data("silver", "weather_cleaned.parquet", "parquet")
traffic_clean = load_data("silver", "traffic_cleaned.parquet", "parquet")

# --- 4. DASHBOARD TABS ---
tab1, tab2, tab3 = st.tabs(["💾 Cleaned Data Stats", "🎲 Monte Carlo Simulation", "🔍 Factor Analysis"])

# === TAB 1: CLEANED DATASET STATISTICS (SILVER LAYER) ===

with tab1:

    st.header("Silver Layer: Cleaned Data Statistics")



    col1, col2 = st.columns(2)



    with col1:

        st.subheader("🌤️ Weather Dataset")

        if not weather_clean.empty:

            st.metric("Total Weather Records", len(weather_clean))

            st.dataframe(weather_clean.describe(), use_container_width=True)

            st.markdown("**Sample Data:**")

            st.dataframe(weather_clean.head(), use_container_width=True)

        else:

            st.warning("Weather data not found in 'silver' bucket.")

    with col2:

        st.subheader("🚗 Traffic Dataset")

        if not traffic_clean.empty:

            st.metric("Total Traffic Records", len(traffic_clean))

            st.dataframe(traffic_clean.describe(), use_container_width=True)

            st.markdown("**Sample Data:**")

            st.dataframe(traffic_clean.head(), use_container_width=True)

        else:

            st.warning("Traffic data not found in 'silver' bucket.")



# === TAB 2: MONTE CARLO SIMULATION ===
with tab2:
    st.header("Traffic & Accident Risk Prediction")

    if not sim_results.empty:
        total_scenarios = len(sim_results)

        # --- Graph 1: Congestion Risk ---
        st.subheader("1. Traffic Congestion Probability")
        colA, colB = st.columns([3, 1])

        with colA:
            fig_cong = px.histogram(sim_results, x="congestion_prob", nbins=40, 
                                    title=f"Likelihood of Traffic Jams (N={total_scenarios} Scenarios)",
                                    color_discrete_sequence=['#FF4B4B'])
            fig_cong.add_vline(x=0.7, line_dash="dash", line_color="black", annotation_text="Severe Congestion (0.7)")
            st.plotly_chart(fig_cong, use_container_width=True)

        with colB:
            st.info("### Congestion Metrics")
            high_cong = sim_results[sim_results['congestion_prob'] > 0.7].shape[0]
            # Calculate Percentage
            cong_prob = (high_cong / total_scenarios) * 100

            st.metric(
                label="High Congestion Scenarios", 
                value=f"{high_cong}", 
                delta=f"{cong_prob:.2f}% Probability"
            )

        st.divider()

        # --- Graph 2: Accident Risk ---
        if 'accident_risk' in sim_results.columns:
            st.subheader("2. Accident Risk Probability")
            colC, colD = st.columns([3, 1])

            with colC:
                fig_acc = px.histogram(sim_results, x="accident_risk", nbins=40, 
                                       title=f"Likelihood of Accidents (N={total_scenarios} Scenarios)",
                                       color_discrete_sequence=['#FFA500']) # Orange
                fig_acc.add_vline(x=0.5, line_dash="dash", line_color="red", annotation_text="High Danger (0.5)")
                st.plotly_chart(fig_acc, use_container_width=True)

            with colD:
                st.info("### Accident Metrics")
                high_acc = sim_results[sim_results['accident_risk'] > 0.5].shape[0]
                # Calculate Percentage
                acc_prob = (high_acc / total_scenarios) * 100

                st.metric(
                    label="High Accident Scenarios", 
                    value=f"{high_acc}", 
                    delta=f"{acc_prob:.2f}% Probability"
                )
        else:
            st.warning("⚠️ 'accident_risk' data not found. Please re-run the simulation update step.")

# === TAB 3: FACTOR ANALYSIS ===
with tab3:
    st.header("Weather Impact Detection")
    if not factor_loadings.empty:
        # --- FIX: Set the Variable Names as the Index ---
        # When pandas reads the CSV, it often names the first column "Unnamed: 0"
        # We set this as the index so the Heatmap uses the names (Rain, Wind) instead of 0,1,2
        if "Unnamed: 0" in factor_loadings.columns:
            factor_loadings = factor_loadings.set_index("Unnamed: 0")

        # Heatmap
        fig_heat = px.imshow(factor_loadings, text_auto=True, aspect="auto",
                             color_continuous_scale="RdBu_r", 
                             title="Factor Loadings Heatmap (Correlations)")

        # Update layout to make sure labels are easy to read
        fig_heat.update_layout(yaxis_title="Observed Variables", xaxis_title="Latent Factors")

        st.plotly_chart(fig_heat, use_container_width=True)

        st.info("""
        **Interpretation:**
        * **Factor 1:** High loadings on Rain/Visibility -> Represents **"Weather Severity"**.
        * **Factor 2:** High loadings on Traffic Volume -> Represents **"Traffic Demand"**.
        * **Factor 3:** High loadings on Temp/Humidity -> Represents **"Environmental Comfort"**.
        """)
