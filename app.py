import streamlit as st
import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_anthropic import ChatAnthropic
from langchain_chroma import Chroma
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings


st.title("📄 Chat with My Resume")
st.write("Upload a resume and ask questions about the candidate's experience!")

st.sidebar.header("Setup")
anthropic_api_key = st.sidebar.text_input("Enter your Anthropic API Key", type="password")
uploaded_file = st.sidebar.file_uploader("Upload your Resume (PDF)", type="pdf")

if uploaded_file and anthropic_api_key:
    os.environ["ANTHROPIC_API_KEY"] = anthropic_api_key
    if "rag_chain" not in st.session_state:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            temp_file.write(uploaded_file.getvalue())
            temp_file_path = temp_file.name

        with st.spinner("Processing your resume..."):
            loader = PyPDFLoader(temp_file_path)
            docs = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
            chunks = text_splitter.split_documents(docs)

            embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
            vector_store = Chroma.from_documents(documents=chunks, embedding=embeddings)
            
            retriever = vector_store.as_retriever(search_kwargs={"k": 3})

            llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
            
            system_prompt = (
                "You are a helpful assistant acting as a recruiter's guide to the candidate's resume. "
                "Use the provided context to answer the user's questions about the candidate. "
                "If the answer is not in the context, say that you don't know, but be polite. "
                "\n\n"
                "Context: {context}"
            )
            prompt = ChatPromptTemplate.from_messages([
                ("system", system_prompt),
                ("human", "{input}")
            ])

            question_answer_chain = create_stuff_documents_chain(llm, prompt)
            st.session_state.rag_chain = create_retrieval_chain(retriever, question_answer_chain)
            os.remove(temp_file_path)
            st.sidebar.success("Resume processed and ready!")

    user_query = st.chat_input("E.g., What is this candidate's experience with Python?")
    
    if user_query:
        st.chat_message("user").write(user_query)
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_chain.invoke({"input": user_query})
                st.write(response["answer"])

elif not anthropic_api_key:
    st.info("Please enter your Anthropic API key in the sidebar to start.")
elif not uploaded_file:
    st.info("Please upload a PDF resume in the sidebar to start.")