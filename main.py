import streamlit as st
from langchain_experimental.agents import create_csv_agent
from langchain.llms import OpenAI
from dotenv import load_dotenv

def main():

    load_dotenv()

    st.set_page_config(page_title="Carbon Credit Agent 🌿")
    st.header("🌿 Carbon Credit Agent 🌿")

    user_csv = st.file_uploader("Upload CSV file here", type="csv")

    if user_csv is not None:
        user_question = st.text_input("Ask a question about the data:")

        llm = OpenAI(temperature=0) #0 is non creative. Gives exactly the same thing everytime the same prompt is given.
        agent = create_csv_agent(llm, user_csv, verbose = True, allow_dangerous_code = True) 
        #verbose shows the thought process of the agent.
        #allow_dangerous_code allows the agent to run code for the analysis. Its dangerous and needs backup. 
        #DO NOT RUN ON ORIGINAL DATA. RUN ON A COPY OF THE DATA.

        if user_question is not None and user_question != "":
            st.write("Your question was: ", user_question)

if __name__ == "__main__":
    main()