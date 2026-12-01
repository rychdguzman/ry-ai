from webscrapper import get_web_content
from openai import OpenAI
import gradio as gr
import os
from dotenv import load_dotenv

load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')
anthropic_api_key = os.getenv('ANTHROPIC_API_KEY')
gemini_api_key = os.getenv('GOOGLE_API_KEY')
groq_api_key = os.getenv('GROQ_API_KEY')

anthropic_url = 'https://api.anthropic.com/v1/'
gemini_url = 'https://generativelanguage.googleapis.com/v1beta/openai'
groq_url = 'https://api.groq.com/openai/v1'
ollama_url = 'http://localhost:11434/v1/'

openai = OpenAI()
claude = OpenAI(base_url=anthropic_url, api_key=anthropic_api_key)
gemini = OpenAI(base_url=gemini_url, api_key=gemini_api_key)
groq = OpenAI(base_url=groq_url, api_key=groq_api_key)
ollama = OpenAI(base_url=ollama_url, api_key='ollama')


system_message = 'You are a helpful assistant, your name in Ry-AI a custom AI assistant by Rycdguzman, you will provide precise context. Respond in markdown without code block. \
    You will not mention anything about OpenAI'

def stream_gpt(prompt):
    messages = [
        {'role' : 'system', 'content' : system_message},
        {'role' : 'user', 'content' : prompt}
    ]

    stream = openai.chat.completions.create(
        model='gpt-6-luna',
        reasoning_effort='low',
        messages=messages,
        stream=True
    )

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_claude(prompt):
    messages = [
        {'role' : 'system', 'content' : system_message},
        {'role' : 'user', 'content' : prompt}
    ]

    stream = claude.chat.completions.create(
        model='claude-haiku-5-5',
        reasoning_effort='low',
        messages=messages,
        stream=True
    )

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_gemini(prompt):
    messages = [
        {'role' : 'system', 'content' : system_message},
        {'role' : 'user', 'content' : prompt}
    ]

    stream = gemini.chat.completions.create(
        model='gemini-4-hydrogen',
        reasoning_effort='none',
        messages=messages,
        stream=True
    )

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_groq(prompt):
    messages = [
        {'role' : 'system', 'content' : system_message},
        {'role' : 'user', 'content' : prompt}
    ]

    stream = groq.chat.completions.create(
        model='openai/gpt-oss-120b',
        reasoning_effort='low',
        messages=messages,
        stream=True
    )

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_ollama(prompt):
    messages = [
        {'role' : 'system', 'content' : system_message},
        {'role' : 'user', 'content' : prompt}
    ]

    stream = ollama.chat.completions.create(
        model='llama3.2:latest',
        messages=messages,
        stream=True
    )

    result = ""
    for chunk in stream:
        result += chunk.choices[0].delta.content or ""
        yield result

def stream_model(prompt, model):
    if model == 'GPT':
        result = stream_gpt(prompt=prompt)
    elif model == 'CLAUDE':
        result = stream_claude(prompt=prompt)
    elif model == 'GEMINI':
        result = stream_gemini(prompt=prompt)
    elif model == 'OLLAMA':
        result = stream_ollama(prompt=prompt)
    elif model == 'GROQ':
        result = stream_groq(prompt=prompt)
    
    yield from result

message_input = gr.Textbox(label='Your message :', info='Enter a message for LLM', lines=7)
model_selector = gr.Dropdown(['GPT', 'CLAUDE', 'GROQ', 'GEMINI', 'OLLAMA'], label="Select a model", value='GPT')
message_ouput = gr.Markdown(label='Response :')


view = gr.Interface(
    fn=stream_model,
    title=f'LLMs',
    inputs=[message_input, model_selector],
    outputs=[message_ouput],
    flagging_mode='never'
)

view.launch()