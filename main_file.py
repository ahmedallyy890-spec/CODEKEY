import streamlit as st
from groq import Groq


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


py_code1 = """
print("hello world")
print(5)
print(1+2)"""

py_code2 = """
name = "ahmed"
age = 12
print("hello, " + name + "!")"""


js_code1 = """
console.log("hello world");
console.log(5);
console.log(1 + 2);"""

js_code2 = """
let name = "ahmed";
let age = 12;
console.log("hello, " + name + "!");"""


html_code1 = """
<h1>hello world</h1>
<p>5</p>
<p>welcome to codekey!</p>"""

html_code2 = """
<p id="greeting">hello, ahmed!</p>
<a href="https://example.com">Click here</a>"""


css_code1 = """
h1 {
    color: blue;
    font-size: 32px;
    background-color: yellow;
}"""

css_code2 = """
:root {
    --main-color: blue;
    -title-size: 32px;
}

h1 {
    color: var(--main-color);
    font-size: var(--title-size);
}"""

c_code1 = """
#include <stdio.h>

int main() {
    printf("hello world\\n");
    printf("%d\\n", 5);
    printf("%d\\n", 1 + 2);
    return 0;
}"""

c_code2 = """
#include <stdio.h>

int main() {
    char name[] = "ahmed";
    int age = 12;
    printf("hello, %s!\\n", name);
    return 0;
}"""

cpp_code1 = """#include <iostream>
using namespace std;

int main() {
    cout << "hello world" << endl;
    cout << 5 << endl;
    cout << 1 + 2 << endl;
    return 0;
}"""

cpp_code2 = """#include <iostream>
#include <string>
using namespace std;

int main() {
    string name = "ahmed";
    int age = 12;
    cout << "hello, " << name << "!" << endl;
    return 0;
}"""

def generate_content():


    st.subheader(f"Basics of {program_lang}:")


    if program_lang == "Python":

        st.write("Python is from easiest programming languages, In python, there's thing called «Functions»" \
        ", functions is a code you can summon it in any time without repeat code, there's functions already" \
        " exists in python, we will strat with that, the first function is «print», this function can " \
        " display text or number or anything.")


        st.code(
            py_code1,
            language="python"
        )


        st.divider()
        st.write("Result:")
        st.write("hello world")
        st.write("5")
        st.write("3")
        st.divider()


        st.write("but what's the difference between ''hello world'' and 5 ? in programming, there are " \
        "«Data types», data types are how the memory store the data. the types of data in python " \
        "are: ")

        st.divider()

        st.write(" integer - int - , float, string - str -, boolean - bool -, list, dictionary - dict - ")

        st.divider()


        st.write("- Integer: integer is a true number without any decimals, example: 0, 8, 20.")
        st.write("- Float: float is a decimal number, example: 2.5, 3.9, 7.3.")
        st.write("- String: string is a text, example: ''hello'', ''welcome to codekey !''")
        st.write("\u2800\u2800-- Note: you can type in it chart or symbol or number, but the memory will store this as text.")
        st.write("- Boolean: boolean is a logical value stores as True or False.")
        st.write("- List: list is a thing has many values store as list, example: ['david', 'john'].")
        st.write("- Dictionary: dict is a thing has the object and what is it relate to")
        st.write("example: {'name': 'ana', 'age': 12}.")
        st.divider()


        st.write("But I need to save this value, how can I do that ? by «Variables» ! variables is a thing that" \
        "store the value in special place.")

        st.code(
            py_code2,
            language="python"
        )

        st.link_button(label="Crash course in Python", url="https://www.w3schools.com/python/python_intro.asp")

    elif program_lang == "Javascript":

        st.write(
            "JavaScript is one of the most popular programming languages. In JS, there is a thing called «Functions»"
            ", functions are code you can summon at any time without repeating code. There are functions that already"
            " exist in JS, we will start with that: the first function is «console.log», this function can"
            " display text or numbers or anything."
        )

        st.code(
            js_code1,
            language="javascript"
        )

        st.divider()
        st.write("Result:")
        st.write("hello world")
        st.write("5")
        st.write("3")
        st.divider()

        st.write(
            "but what's the difference between ''hello world'' and 5 ? in programming, there are"
            " «Data types», data types are how the memory stores the data. The main types of data in JavaScript"
            " are:"
        )

        st.divider()

        st.write(" number, string, boolean, array, object ")

        st.divider()

        st.write("- Number: number can be a whole number without decimals (example: 0, 8, 20) or a decimal number (example: 2.5, 3.9, 7.3).")
        st.write("- String: string is a text, example: ''hello'', ''welcome to codekey !''")
        st.write("\u2800\u2800-- Note: you can type characters, symbols, or numbers in it, but the memory will store this as text.")
        st.write("- Boolean: boolean is a logical value stored as true or false.")
        st.write("- Array: array is a thing that has many values stored as a list, example: ['david', 'john'].")
        st.write("- Object: object is a thing that has keys and the values they relate to,")
        st.write("example: {name: 'ana', age: 12}.")
        st.divider()

        st.write(
            "But I need to save this value, how can I do that ? by «Variables» ! variables are things that"
            " store the value in a special place (using let or const)."
        )

        st.code(
            js_code2,
            language="javascript"
        )

        st.link_button(label="Crash course in JS", url="https://www.w3schools.com/js/js_intro.asp")


    elif program_lang == "HTML":

        st.write(
            "HTML is the main language used to build web pages. In HTML, there is a thing called «Tags»"
            ", tags are special keywords inside angle brackets that tell the browser how to display content."
            " We will start with basic tags: «<h1>» and «<p>», these tags can"
            " display headings, text, or numbers on the page."
        )

        st.code(
            html_code1,
            language="html"
        )

        st.divider()
        st.write("Result:")
        st.write("**hello world**")
        st.write("5")
        st.write("welcome to codekey!")
        st.divider()

        st.write(
            "but what's the difference between ''<h1>'' and ''<p>'' ? in HTML, there are different"
            " «Elements (Tags)», elements tell the browser what kind of content each part is. The main types of tags in HTML"
            " are:"
        )

        st.divider()

        st.write(" heading - h1..h6 -, paragraph - p -, link - a -, image - img -, list - ul/ol -, container - div - ")

        st.divider()

        st.write("- Heading (`<h1>` to `<h6>`): heading is a title text, `<h1>` is the biggest and `<h6>` is the smallest.")
        st.write("- Paragraph (`<p>`): paragraph is used for normal text, example: `<p>hello</p>`, `<p>welcome to codekey !</p>`.")
        st.write("- Link (`<a>`): link is used to go to another page or website.")
        st.write("\u2800\u2800-- Note: you can wrap text or an image inside `<a>...</a>` to make it clickable.")
        st.write("- Image (`<img>`): image is used to show a picture on the page.")
        st.write("- List (`<ul>` / `<ol>`): list is a tag that holds many items using `<li>`, example: `<ul><li>david</li><li>john</li></ul>`.")
        st.write("- Container (`<div>`): div is a box used to group other elements together.")
        st.divider()

        st.write(
            "But what if I need to give a tag extra information, like a website link or a name ? by «Attributes» ! attributes are things that"
            " store extra settings or values inside the opening tag."
        )

        st.code(
            html_code2,
            language="html"
        )

        st.link_button(label="Crash course in HTML", url="https://www.w3schools.com/html/html_intro.asp")


    elif program_lang == "CSS":

        st.write("CSS is the easiest way to style web pages. In CSS, there are things called «Rules», " \
                "a rule tells the browser how an HTML element should look. A rule has a «Selector» " \
                "(what you want to style) and «Properties» (how you want to style it). We will start " \
                "with the «color» property, this property changes the text color.")


        st.code(
            css_code1,
            language="css"
        )


        st.divider()
        st.write("Result:")
        st.write("The heading (h1) will appear with blue text, a size of 32px, and a yellow background.")
        st.divider()


        st.write("but what's the difference between color and font-size ? in CSS, there are many " \
                "«Properties», properties control different parts of the element's design. some of " \
                "the most common properties in CSS are: ")

        st.divider()

        st.write(" color, background-color, font-size, margin, padding, border ")

        st.divider()


        st.write("- color: changes the text color, example: red, blue, #000000.")
        st.write("- background-color: changes the background color behind the element, example: yellow, white.")
        st.write("- font-size: controls how big or small the text is, example: 16px, 24px, 32px.")
        st.write("\u2800\u2800-- Note: px stands for pixels, one of the most common units in CSS.")
        st.write("- margin: adds empty space outside the element's border.")
        st.write("- padding: adds empty space inside the element, between the content and the border.")
        st.write("- border: draws a line around the element, example: 2px solid black.")
        st.divider()


        st.write("But I need to reuse the same color or size in many places, how can I do that ? " \
                "by «Variables» ! CSS variables store a value inside a special name so you can reuse it anywhere.")

        st.code(
            css_code2,
            language="css"
        )

        st.link_button(label="Crash course in CSS", url="https://www.w3schools.com/css/css_intro.asp")
    
    elif program_lang == "C":

        st.write("C is one of the most powerful and foundational programming languages. In C, there are things called «Functions», " \
                "functions are blocks of code you can call at any time without repeating code. There are functions that already " \
                "exist in C libraries. We will start with «printf», this function can " \
                "display text, numbers, or anything on the screen.")


        st.code(
            c_code1,
            language="c"
        )


        st.divider()
        st.write("Result:")
        st.write("hello world")
        st.write("5")
        st.write("3")
        st.divider()


        st.write("but what's the difference between \"hello world\" and 5 ? in programming, there are " \
                "«Data types», data types are how the memory stores the data. the main types of data in C " \
                "are: ")

        st.divider()

        st.write(" integer - int - , float, double, character - char -, string - char[] -, array ")

        st.divider()


        st.write("- Integer (int): a whole number without any decimals, example: 0, 8, 20.")
        st.write("- Float (float): a decimal number, example: 2.5, 3.9, 7.3.")
        st.write("- Double (double): a decimal number with higher precision than float, example: 3.14159.")
        st.write("- Character (char): a single letter, symbol, or digit inside single quotes, example: 'a', '5', '!'.")
        st.write("- String (char[]): a text stored as an array of characters, example: \"hello\", \"welcome to codekey !\"")
        st.write("\u2800\u2800-- Note: in C, you can store symbols or numbers in a string, and memory will store them as text.")
        st.write("- Array: a list of multiple values of the same data type, example: int nums[] = {1, 2, 3}.")
        st.divider()


        st.write("But I need to save these values, how can I do that ? by «Variables» ! in C, variables " \
                "store a value in a special place, and you must write the data type before the variable name.")

        st.code(
            c_code2,
            language="c"
        )

        st.link_button(label="Crash course in C", url="https://www.w3schools.com/c/c_intro.php")

    elif program_lang == "C++":

        st.write(
            "C++ is one of the most powerful and fast programming languages. In C++, there's something called «Functions»"
            ", functions are blocks of code you can call at any time without repeating yourself. There are also built-in"
            " tools and functions that already exist in C++ libraries. To display output on the screen, we use «cout»"
            " (which stands for 'character output'), and it can display text, numbers, or almost anything."
        )

        st.code(
            cpp_code1,
            language="cpp"
        )

        st.divider()
        st.write("Result:")
        st.write("hello world")
        st.write("5")
        st.write("3")
        st.divider()

        st.write(
            "But what's the difference between \"hello world\" and 5? In programming, there are "
            "«Data types». Data types tell the memory how to store the data. In C++, you have to"
            " specify the data type when creating a variable. The main types of data in C++ are: "
        )

        st.divider()

        st.write(" integer (int), float, double, character (char), string, boolean (bool) ")

        st.divider()

        st.write("- Integer (int): a whole number without any decimals, example: 0, 8, 20.")
        st.write("- Float: a decimal number, example: 2.5f, 3.9f, 7.3f.")
        st.write("- Double: a decimal number with higher precision (holds more digits after the dot), example: 3.14159.")
        st.write("- Character (char): a single letter, symbol, or digit inside single quotes, example: 'a', '5', '!'.")
        st.write("- String: a text inside double quotes (requires #include <string>), example: \"hello\", \"welcome to codekey !\"")
        st.write("\u2800\u2800-- Note: you can type letters, symbols, or numbers inside it, but memory stores it as text.")
        st.write("- Boolean (bool): a logical value stored as true or false (lowercase in C++).")
        st.divider()

        st.write(
            "But I need to save these values, how can I do that? By using «Variables»! Variables are containers that "
            "store a value in a special place in memory. In C++, you must write the data type before the variable name."
        )

        st.code(
            cpp_code2,
            language="cpp"
        )

        st.link_button(label="Crach course in C++", url="https://www.w3schools.com/cpp/cpp_intro.asp")


def ai_answer():

    client = Groq(api_key=api_key)
    model = "openai/gpt-oss-20b"

    
    system_conditions = (f"This question from CODEKEY App ! 🍪"
    
                    f"This is question in {program_lang} lang "
                        
                    f"in {ide} enviroment "
                        
                    f"and the user's level is {academic_level.lower()}.\n"
                        
                    f"IMPORTANT ROLE: if teh question doesn't realte to this data, don't answer and "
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

    generate_content()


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
