import os
import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

template="""
     Below is a draft text that may be poorly worded.
    Your goal is to:
    - Properly redact the draft text
    - Convert the draft text to a specified tone
    - Convert the draft text to a specified dialect

    Here are some examples different Tones:
    - Formal: Greetings! OpenAI has announced that Sam Altman is rejoining the company as its Chief Executive Officer. After a period of five days of conversations, discussions, and deliberations, the decision to bring back Altman, who had been previously dismissed, has been made. We are delighted to welcome Sam back to OpenAI.
    - Informal: Hey everyone, it's been a wild week! We've got some exciting news to share - Sam Altman is back at OpenAI, taking up the role of chief executive. After a bunch of intense talks, debates, and convincing, Altman is making his triumphant return to the AI startup he co-founded.  

    Here are some examples of words in different dialects:
    - American: French Fries, cotton candy, apartment, garbage, \
        cookie, green thumb, parking lot, pants, windshield
    - British: chips, candyfloss, flag, rubbish, biscuit, green fingers, \
        car park, trousers, windscreen

    Example Sentences from each dialect:
    - American: Greetings! OpenAI has announced that Sam Altman is rejoining the company as its Chief Executive Officer. After a period of five days of conversations, discussions, and deliberations, the decision to bring back Altman, who had been previously dismissed, has been made. We are delighted to welcome Sam back to OpenAI.
    - British: On Wednesday, OpenAI, the esteemed artificial intelligence start-up, announced that Sam Altman would be returning as its Chief Executive Officer. This decisive move follows five days of deliberation, discourse and persuasion, after Altman's abrupt departure from the company which he had co-established.

    Please start the redaction with a warm introduction. Add the introduction \
        if you need to.
    
    Below is the draft text, tone, and dialect:
    DRAFT: {draft}
    TONE: {tone}
    DIALECT: {dialect}

    YOUR {dialect} RESPONSE:
"""
#PromptTemplate variables definition
prompt=PromptTemplate(
    input_variables=["tone","dialect","draft"],template=template
)
#LLM and Key Loading Function
def load_llm(user_api_key):
    """Loagic for loading the chain you want to use should go here"""
    model=ChatOpenAI(
    base_url="https://api.groq.com/openai/v1",
    model="openai/gpt-oss-120b",
    api_key=user_api_key,
    temperature=0.0,)
    return model

#Page title and header
st.set_page_config(page_title="Slang to Formal", page_icon="✨")
st.header("✨ Slang to Formal Converter")

col1,col2=st.columns(2)

with col1:
    st.markdown("Re-write your text in different styles.")

with col2:
    st.write("Contact With [AP-Solutions](https://portfolio-sandy-sigma-49.vercel.app) to build your AI Projects")


# Input Groq API Key

st.markdown("## Enter Your Groq API key")
def get_api_key():
    input_text=st.text_input(label="Groq API Key",placeholder="Ex: sk-2twmA8tfCb8un4...",key="groq_api_key_input",type="password")
    return input_text

groq_api_key=get_api_key()

#Input
st.markdown("## Enter the text you want to re-write")
def get_draft():
    draft_text=st.text_area(
        label="Text",
        label_visibility="collapsed",
        placeholder="Your Text...",
        key="draft_input"
        )
    return draft_text

draft_input=get_draft()


# Setting the length of input to 700 words 
if len(draft_input.split(" "))>700:
    st.write("Please enter a shorter text. The maximum length is 700 words")
    st.stop()

#Prompt template tuning options

col1,col2=st.columns(2)

with col1:
    option_dialect=st.selectbox(
        'Which English Dialect would you like?',
        ('American','British')
    )

with col2:
    option_tone=st.selectbox(
        'Which tone would you like your redaction to have?',
        ('Formal','Informal')
    )

# Output 
st.markdown("### Your Re-written text:")

if draft_input:
    if not groq_api_key:
        st.warning("⚠️ Please enter your Groq API key to continue. "
        "[Get it here](https://console.groq.com/keys)")
        st.stop()

    llm=load_llm(user_api_key=groq_api_key)

    prompt_with_draft=prompt.format(
        tone=option_tone,
        dialect=option_dialect,
        draft=draft_input
    )

    response=llm.invoke(prompt_with_draft)
    st.write(response.content)