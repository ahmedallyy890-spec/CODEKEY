import streamlit as st
from groq import Groq
import g_function as g


st.set_page_config(
    page_title="CODEKEY",
    page_icon="🍪"
)


page_sidebar = st.sidebar

program_langs = ["Python", "Javascript", "HTML", "CSS", 
                "C", "C++"]

academic_levels = ["Beginner", "Junior", "Senior", "Staff"]

IDEs = ["VS Code", "Visual studio", "Antigravity IDE", 
        "Antigravity App", "Claude Code", "Codex",
        "PyCharm", "Github Codespace"]

details_levels = ["Simple 💡", "Detailed 📚"]


with page_sidebar:

    st.title("Your Data")

    name = st.text_input(label="Enter your name:", placeholder="John Doe")

    program_lang = st.selectbox(label="Enter the programming lang 💻:",
                        options=program_langs)

    academic_level = st.selectbox(label="Enter your programming level 🎓:",
                        options=academic_levels)

    ide = st.selectbox(label="Enter your coding enviroment 📝:",
                        options=IDEs)

    api_key = st.text_input(label="Enter your Groq API Key 🔑:", placeholder="gsk.....", type="password")


st.title("CODEKEY 🍪")
st.write("The golden cookie for programming !")


tab1, tab2, tab3 = st.tabs([
    "What's programming ?",
    f"Basics of {program_lang}",
    "AI Assistant"
])


def ai_answer():

    client = Groq(api_key=api_key)
    model = "openai/gpt-oss-20b"

    
    system_conditions = (f"This question from CODEKEY App ! 🍪"
    
                    f"This is question in {program_lang} lang "
                    f"in {topic} topic "
                    f"in {ide} enviroment "
                    f"with {details_level.lower()} details level "
                    f"and the user's level is {academic_level.lower()}.\n"
                        
                    f"IMPORTANT ROLE: if teh question doesn't relate to this data, don't answer and "
                    f"send a warning message.")

    
    if not question:
        return
    
    elif not api_key:
                
        st.error("Please enter the API Key.")
    
    elif not topic:
                
            st.error("Please enter the topic.")
        
    else:
        
        try:
        
            response = client.chat.completions.create(
                        model=model,
                        messages=[{"role": "user", "content": question}, {"role": "user", "content": question},
                                {"role": "system", "content": system_conditions}]
            )
        
        
            st.header("The Answer 📃:")
            st.write(response.choices[0].message.content)

        except Exception as error:
            st.error(f"Error: {error}")



with tab1:

    st.subheader("What's meant by programming ?")

    st.divider()


    st.write("« Programming is the method used to interact with a computer to create software, " \
    
    "programs, and websites; it can also be employed to automate computational tasks." \
    
    " Programming and automation are valuable for all employees—not just professional programmers—since" \
    
    " many office jobs involve repetitive, tedious tasks. By using programming to have your computer" \
    
    " handle these tasks automatically, you can save your time for more complex work and become" \
    
    " a highly efficient professional. »")


    st.divider()


with tab2:

    g.generate_content(program_lang)


with tab3:

    st.subheader("Cookie Assistant 🍪👾")

    col1, col2 = st.columns(2)

    with col1:

        details_level = st.selectbox(label="Details Level:", options=details_levels)

    with col2:

        topic = st.text_input(label="Main topic:", placeholder="e. g, Python variables")

    question = st.text_input(label="Enter your question:")

    if st.button("Send ➤"):

        ai_answer()
