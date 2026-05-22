import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("recommendation_model.pkl", "rb"))

# Page configuration
st.set_page_config(
    page_title="Retail Recommendation System",
    layout="centered"
)

# Title
st.markdown(
    "<h1 style='text-align:center;'>🛍 Online Retail Recommendation System</h1>",
    unsafe_allow_html=True
)

st.write("")

# Input box
product_name = st.text_input(
    "Enter Product Name"
)

# Recommendation function
def recommend_products(product_name, num_recommendations=5):

    if product_name not in model.columns:
        return ["Product not found"]

    similar_products = model[product_name].sort_values(
        ascending=False
    )

    recommendations = similar_products.iloc[
        1:num_recommendations+1
    ]

    return recommendations.index.tolist()

# Recommend button
if st.button("Recommend Products"):

    recommendations = recommend_products(product_name)

    st.subheader("Recommended Products")

    for product in recommendations:
        st.success(product)