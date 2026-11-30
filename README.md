# Ry-AI — Multi-Model Personal AI Assistant

**Ry-AI** is a personal AI assistant developed by Rycdguzman, designed to integrate multiple frontier Large Language Models (LLMs) and locally hosted models into a unified conversational interface.

Built with Python and Gradio, the application provides a centralized environment for interacting with different AI providers, experimenting with their capabilities, and exploring multi-model AI integration.

The project aims to make switching between cloud-based and locally hosted language models seamless while maintaining a consistent user experience.

## Features

- **Multi-LLM Integration:** Designed to support multiple AI providers through a unified application.
- **Frontier LLM Support:** Integrates with GPT, Claude, and Gemini through their respective API endpoints.
- **Groq Integration:** Supports access to LLMs through Groq's API infrastructure.
- **Local LLM Integration:** Connects to locally hosted models through Ollama.
- **Streaming Responses:** Displays generated responses incrementally instead of waiting for the entire completion.
- **Interactive Chat Interface:** Uses Gradio to provide a simple interface for submitting prompts and viewing AI-generated responses.
- **Centralized Configuration:** Uses environment variables to manage API credentials securely.
- **Consistent Assistant Persona:** Implements a shared system prompt to maintain the Ry-AI identity across supported models.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Gradio | Interactive web interface |
| OpenAI Python SDK | Unified API client interface |
| GPT | Frontier LLM integration |
| Anthropic Claude | Frontier LLM integration |
| Google Gemini | Frontier LLM integration |
| Groq | LLM API integration |
| Ollama | Local LLM hosting and inference |
| python-dotenv | Environment variable management |

## Architecture

Ry-AI uses a provider-based architecture where each LLM has its own client configuration and response-generation function.

```text
                   ┌─────────────────────┐
                   │     Gradio UI       │
                   │  Message + Model    │
                   │     Selection       │
                   └──────────┬──────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │    Model Router     │
                   │   stream_model()    │
                   └──────────┬──────────┘
                              │
             ┌────────────────┼────────────────┐
             │                │                │
             ▼                ▼                ▼
        ┌─────────┐      ┌─────────┐      ┌─────────┐
        │   GPT   │      │ Claude  │      │ Gemini  │
        └─────────┘      └─────────┘      └─────────┘
             │                │                │
             └────────────────┼────────────────┘
                              │
             ┌────────────────┴────────────────┐
             │                                 │
             ▼                                 ▼
        ┌─────────┐                      ┌─────────┐
        │  Groq   │                      │ Ollama  │
        └─────────┘                      └─────────┘
             │                                 │
             ▼                                 ▼
       Cloud Inference                   Local Inference
```

### Model Providers

| Provider | Connection | Implementation Status |
|---|---|---|
| GPT | OpenAI API | Streaming implemented |
| Claude | Anthropic API | Planned |
| Gemini | Google API | Planned |
| Groq | Groq API | Planned |
| Ollama | Localhost | Planned |

*Note: The current code establishes client configurations for all five providers, but only the GPT response-generation function and model routing for GPT are implemented.*

## Project Structure

```text
Ry-AI/
│
├── main.py                 # Main application and Gradio interface
├── webscrapper.py          # Website content extraction module
├── .env                    # API credentials (not committed)
├── .gitignore              # Excluded files and secrets
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/rychdguzman//Ry-AI.git
cd Ry-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install openai gradio python-dotenv
```

Install any additional dependencies required by your web scraping module.

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key
```

Never commit your `.env` file or expose API credentials in your repository.

### 5. Configure Ollama (Optional)

To use locally hosted models, install [Ollama](https://ollama.com/) and start its local service.

Pull a model:

```bash
ollama pull llama3.2
```

Ensure the Ollama service is accessible at:

```text
http://localhost:11434
```

### 6. Run the Application

```bash
python main.py
```

Open the local Gradio URL displayed in your terminal to interact with Ry-AI.

## Usage

1. Launch the application.
2. Enter a prompt in the message input field.
3. Select an available LLM from the model dropdown.
4. Submit your message.
5. View the generated response through the streaming interface.

## Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Authentication for GPT |
| `ANTHROPIC_API_KEY` | Authentication for Claude |
| `GOOGLE_API_KEY` | Authentication for Gemini |
| `GROQ_API_KEY` | Authentication for Groq |
 
Ollama runs locally and uses a placeholder API key in the current client configuration.

## Roadmap

- [x] Establish multiple LLM provider configurations.
- [x] Implement GPT streaming responses.
- [x] Build an interactive Gradio interface.
- [ ] Implement Claude streaming integration.
- [ ] Implement Gemini streaming integration.
- [ ] Implement Groq streaming integration.
- [ ] Implement Ollama streaming integration.
- [ ] Complete model routing for all providers.
- [ ] Add conversation history and persistent memory.
- [ ] Integrate web search and website content extraction.
- [ ] Implement tool calling and function execution.
- [ ] Develop an agentic workflow for autonomous task execution.
- [ ] Add configurable system prompts and model parameters.

## Project Goals

Ry-AI is an ongoing exploration of multi-model AI development, provider interoperability, and locally hosted AI systems.

The long-term vision is to develop a personal AI assistant capable of leveraging different language models depending on the task, integrating external tools, retrieving relevant information, and executing useful workflows.

Rather than relying on a single LLM provider, Ry-AI explores a flexible architecture that combines cloud-based intelligence with local inference.

## Author

**Rycdguzman**

Solutions Developer | Full Stack Engineer | AI Engineer

- Portfolio: https://reliablebposervices.com
- GitHub: https://github.com/rychdguzman/

---

*Ry-AI — One personal assistant. Multiple intelligence engines.*