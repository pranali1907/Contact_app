import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Contact App", page_icon="📞")

st.title("📞 Contact App Using API")
st.write("Click the button below to fetch user data from the API.")

if st.button("Fetch User Data"):

    # Fetch data from API
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()

    st.success("User data fetched successfully!")

    user_list = []

    # Extract required data
    for user in users:
        user_data = {
            "ID": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "City": user["address"]["city"],
            "Company": user["company"]["name"]
        }

        user_list.append(user_data)

    # Create DataFrame
    df = pd.DataFrame(user_list)

    st.subheader("Contact Details")
    st.dataframe(df, use_container_width=True)