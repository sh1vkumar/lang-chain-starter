import os
import sys
import streamlit as st
from dotenv import load_dotenv
from langchain.llms import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.chains import SequentialChain
from langchain.memory import ConversationBufferMemory

# Load environment variables
load_dotenv()

class LangChainApp:
    def __init__(self):
        self.llm = OpenAI(temperature=0.7)
        self.setup_memory()
        self.setup_chains()
        
    def setup_memory(self):
        """Setup conversation memory"""
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
    def setup_chains(self):
        """Setup different LangChain chains"""
        # Basic question answering chain
        self.qa_prompt = PromptTemplate(
            input_variables=["question"],
            template="Answer the following question clearly and concisely: {question}"
        )
        self.qa_chain = LLMChain(
            llm=self.llm,
            prompt=self.qa_prompt,
            verbose=True
        )
        
        # Sentiment analysis chain
        self.sentiment_prompt = PromptTemplate(
            input_variables=["text"],
            template="Analyze the sentiment of the following text and classify it as positive, negative, or neutral. Explain your reasoning in one sentence: {text}"
        )
        self.sentiment_chain = LLMChain(
            llm=self.llm,
            prompt=self.sentiment_prompt,
            verbose=True
        )
        
        # Summarization chain
        self.summary_prompt = PromptTemplate(
            input_variables=["text"],
            template="Summarize the following text in 3-5 sentences: {text}"
        )
        self.summary_chain = LLMChain(
            llm=self.llm,
            prompt=self.summary_prompt,
            verbose=True
        )
        
        # Text generation chain
        self.generation_prompt = PromptTemplate(
            input_variables=["topic"],
            template="Generate a 200-300 word passage on the following topic: {topic}"
        )
        self.generation_chain = LLMChain(
            llm=self.llm,
            prompt=self.generation_prompt,
            verbose=True
        )
        
        # Code generation chain
        self.code_prompt = PromptTemplate(
            input_variables=["language", "task"],
            template="Write {language} code to {task}. Include comments explaining the code."
        )
        self.code_chain = LLMChain(
            llm=self.llm,
            prompt=self.code_prompt,
            verbose=True
        )
        
        # Translation chain
        self.translate_prompt = PromptTemplate(
            input_variables=["text", "target_language"],
            template="Translate the following text to {target_language}: {text}"
        )
        self.translate_chain = LLMChain(
            llm=self.llm,
            prompt=self.translate_prompt,
            verbose=True
        )
        
    def answer_question(self, question):
        """Answer a question"""
        return self.qa_chain.run(question)
        
    def analyze_sentiment(self, text):
        """Analyze sentiment of text"""
        return self.sentiment_chain.run(text)
        
    def summarize_text(self, text):
        """Summarize text"""
        return self.summary_chain.run(text)
        
    def generate_text(self, topic):
        """Generate text on a topic"""
        return self.generation_chain.run(topic)
        
    def generate_code(self, language, task):
        """Generate code for a task"""
        return self.code_chain.run(language=language, task=task)
        
    def translate_text(self, text, target_language):
        """Translate text to target language"""
        return self.translate_chain.run(text=text, target_language=target_language)
        
def main():
    st.set_page_config(
        page_title="LangChain Demo",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 LangChain Interactive Demo")
    st.markdown("---")
    
    # Initialize LangChain app
    if "app" not in st.session_state:
        try:
            st.session_state.app = LangChainApp()
            st.success("✅ LangChain initialized successfully!")
        except Exception as e:
            st.error(f"❌ Error initializing LangChain: {str(e)}")
            st.markdown("""
                Please check:
                1. You have an OpenAI API key in your .env file
                2. The API key is valid and has access to GPT models
            """)
            return
            
    # Sidebar navigation
    st.sidebar.title("Features")
    feature = st.sidebar.radio(
        "Select a feature to try:",
        [
            "Question Answering",
            "Sentiment Analysis",
            "Text Summarization",
            "Text Generation",
            "Code Generation",
            "Translation"
        ]
    )
    
    st.markdown(f"## 🎯 {feature}")
    
    # Feature sections
    if feature == "Question Answering":
        question = st.text_input("Ask a question:")
        if st.button("Get Answer"):
            if question:
                with st.spinner("Thinking..."):
                    try:
                        answer = st.session_state.app.answer_question(question)
                        st.success("Answer:")
                        st.write(answer)
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    elif feature == "Sentiment Analysis":
        text = st.text_area("Enter text for sentiment analysis:", height=200)
        if st.button("Analyze Sentiment"):
            if text:
                with st.spinner("Analyzing..."):
                    try:
                        result = st.session_state.app.analyze_sentiment(text)
                        st.success("Analysis:")
                        st.write(result)
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    elif feature == "Text Summarization":
        text = st.text_area("Enter text to summarize:", height=300)
        if st.button("Summarize"):
            if text:
                with st.spinner("Summarizing..."):
                    try:
                        summary = st.session_state.app.summarize_text(text)
                        st.success("Summary:")
                        st.write(summary)
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    elif feature == "Text Generation":
        topic = st.text_input("Enter a topic:")
        if st.button("Generate Text"):
            if topic:
                with st.spinner("Generating..."):
                    try:
                        text = st.session_state.app.generate_text(topic)
                        st.success("Generated Text:")
                        st.write(text)
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    elif feature == "Code Generation":
        language = st.selectbox(
            "Select programming language:",
            ["Python", "JavaScript", "Java", "C++", "SQL"]
        )
        task = st.text_input("Describe the code task:")
        if st.button("Generate Code"):
            if task:
                with st.spinner("Generating code..."):
                    try:
                        code = st.session_state.app.generate_code(language, task)
                        st.success("Generated Code:")
                        st.code(code, language=language.lower())
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    elif feature == "Translation":
        text = st.text_area("Enter text to translate:", height=200)
        target_language = st.selectbox(
            "Select target language:",
            ["Spanish", "French", "German", "Italian", "Chinese", "Japanese"]
        )
        if st.button("Translate"):
            if text:
                with st.spinner("Translating..."):
                    try:
                        translation = st.session_state.app.translate_text(text, target_language)
                        st.success(f"Translation to {target_language}:")
                        st.write(translation)
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        
    st.markdown("---")
    st.markdown(
        """
        ## 📚 What you can learn
        
        This demo showcases various LangChain capabilities:
        
        **Basic Chains**:
        - Simple question-answering
        - Prompt templates
        - LLM integration
        
        **Text Analysis**:
        - Sentiment analysis
        - Text summarization
        - Language translation
        
        **Code Generation**:
        - Programming language support
        - Task-based code generation
        
        **Project Ideas**:
        1. Expand this app with more features
        2. Create a custom chain for your use case
        3. Add memory for conversations
        4. Integrate with external APIs
        5. Build a specialized application
        
        For more information, see the [learning-paths.md](learning-paths.md) file.
        """
    )
    
if __name__ == "__main__":
    main()