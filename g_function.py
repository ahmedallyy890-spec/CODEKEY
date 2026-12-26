import streamlit as st
from content import *

py_code1 = '''
print("hello world")
print(5)
print(1+2)'''

py_code2 = '''
name = "ahmed"
age = 12
print("hello, " + name + "!")'''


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

programs_langs_dict = {

    "Python": py_content,
    "Javascript": js_content,
    "HTML": html_content,
    "CSS": css_content,
    "C": c_content,
    "C++": cpp_content

}


def generate_content(program_lang):

    st.subheader(f"Basics of {program_lang}")

    for lang in programs_langs_dict:

        if program_lang == lang:

            exec(programs_langs_dict[program_lang])
            break
