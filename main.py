import streamlit as st

def main():
    st.set_page_config(page_title="Carbon Credit Agent 🌿")
    st.header("🌿 Carbon Credit Agent 🌿")

    user_csv = st.file_uploader("Upload CSV file here", type="csv")

if __name__ == "__main__":
    main()