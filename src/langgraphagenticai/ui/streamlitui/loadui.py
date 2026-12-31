import streamlit as st 
import os

from src.langgraphagenticai.ui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config=Config()
        self.user_controls={}

    def load_streamlit_ui(self):
        st.set_page_config(page_title = " 🤖 " + self.config.get_pagetitle(), layout="wide")
        st.header(" 🤖 " + self.config.get_pagetitle())

        with st.sidebar:
         ## Get options from Config
            llm_options=self.config.get_llm_options()
            usecase_options=self.config.get_usecase_options()

         ## LLM Selection 
            self.user_controls["selected llm"] = st.selectbox("Select LLM", llm_options)

            if self.user_controls["selected llm"] == 'Groq':

                model_options = self.config.get_groq_model_options()
                self.user_controls["selected_groq_model"] = st.selectbox("Select Model", model_options)
                self.user_controls["GROQ_API_KEY"]=st.session_state["GROQ_API_KEY"]=st.text_input("API KEY", type="password")

            if not self.user_controls["GROQ_API_KEY"]:
                st.warning("⚠️ please enter GROQ API KEY to proceed don't have? please refer to https://console.groq.com/")
                        
            ## Usecase selection
            self.user_controls["selected_usecase"] = st.selectbox("Select Usecases", usecase_options)

        return self.user_controls


              