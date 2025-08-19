import streamlit as st
from scrape import scrape_website, split_dom_content, clean_body_content, extract_body_content
from langchain_openai import OpenAI
from dotenv import load_dotenv
from parse import parse_with_ollama
load_dotenv()


LLM = OpenAI(model="gpt-4.1-nano-2025-04-14")


st.title("Web Scrapper with AI")

url = st.text_input("Enter a website URL: ")

if st.button("Scrape site"):
    st.write("Website is being scrapped!")
    
    result = scrape_website(url)
    body_content = extract_body_content(result)
    cleaned_content = clean_body_content(body_content)
    
    st.session_state.dom_content = cleaned_content
    
    with st.expander("View DOM Content"):
        st.text_area("DOM Content", cleaned_content, height=300)
        
if "dom_content" in st.session_state:
    parse_description = st.text_area("Describe what you want to parse.")
    
    if st.button("Parse Content"):
        if parse_description:
            st.write("Parsing the content...")
            
            dom_chunks = split_dom_content(st.session_state.dom_content)
            # By this way we can use OpenAI LLM.
            # result = LLM.invoke(f"I want you to parse {dom_chunks} with refernce to the query given by the user like this {parse_description}")
            result = parse_with_ollama(dom_chunks, parse_description)
            st.write(result)
            
                    