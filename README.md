# TutorAI – Your YouTube Tutorial Q&A Buddy

Meet TutorAI - your new best friend for understanding YouTube tutorials. Ever watched a tutorial and thought "wait, what did they just say?" or "I need to ask a specific question about this"? Well, TutorAI has got your back!

This clever little assistant lets you **ask questions about any YouTube tutorial** and gets you spot-on answers by diving deep into the transcript. It's powered by some seriously cool tech - a **Retrieval-Augmented Generation (RAG)** pipeline that combines the brains of **LangChain**, **OpenAI**, and **FAISS** to give you answers that actually make sense.

---

## What Makes This Awesome

- **Ask away!** Any question about any YouTube tutorial is fair game
- **Smart answers** that actually understand the context from the transcript
- **Handles the long stuff** - even those marathon 2-hour tutorials (up to 128k tokens with GPT-4 Turbo!)
- **Flexible setup** - use the friendly Streamlit interface or go full developer mode with FastAPI
- **Built for speed** - efficient, fast, and won't break the bank with smart LLM fallbacks

---

## The Magic Behind the Curtain

Here's how the wizardry works:

1. **Transcript Grabber**: Snags the YouTube transcript using `youtube-transcript-api`
2. **Smart Slicing**: Chops those long transcripts into bite-sized, meaningful chunks
3. **Vector Magic**: Transforms chunks and your questions into the same mathematical space using `sentence-transformers`
4. **Super Search**: Stores and finds the most relevant chunks using FAISS + MMR search (fancy stuff!)
5. **Answer Factory**: Feeds the juicy context + your question into an LLM (like GPT-4 Turbo) and voilà!

---

## Who's This For?

- **Students** trying to wrap their heads around programming or math tutorials
- **Professionals** leveling up their skills with webinars
- **Developers** trying to understand those API walkthroughs
- **Accessibility champions** - perfect for users who can't listen to or watch videos

---

## The Tech Arsenal

| Layer         | What We're Using                    |
|---------------|--------------------------------------|
| Transcript    | `youtube-transcript-api`             |
| Chunking      | `RecursiveCharacterTextSplitter`     |
| Embeddings    | `sentence-transformers` or OpenAI    |
| Vector Store  | `FAISS`                              |
| RAG Framework | `LangChain`                          |
| LLM           | `GPT-4 Turbo` (with GPT-3.5 as backup) |
| Frontend      | `Streamlit` or `FastAPI`             |

---

## What's in the Box

```
TutorAI/
│
├── frontend/ # Your choice: Streamlit or FastAPI
│ ├── main.py # The main event
│ └── ui.py # The pretty Streamlit interface
│
├── backend/ # The brains (optional but cool)
│ ├── qa_chain.py # The whole RAG magic
│ ├── vector_store.py # Vector storage and search
│ ├── transcript_utils.py # Transcript fetching & cleanup
│ └── text_splitter.py # Smart text chunking
│
├── config/ # Where the secrets live
│ └── .env # OPENAI_API_KEY=your_key_here
│
├── data/ # Temporary storage for vectors or test files
│
├── requirements.txt # The essential stuff
├── setup.sh # Quick setup script
├── README.md # You're reading this!
└── .gitignore # Keeping secrets safe
```

---

## Let's Get This Party Started

```bash
# Clone the repo
git clone
cd TutorAI

# Set up your virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install the goodies
pip install -r requirements.txt

# Add your OpenAI key to .env
cp env.example .env
# Edit .env with your actual API key
OPENAI_API_KEY=your_openai_api_key_here
```

---

## How to Run

### **Option 1: The Easy Way (Streamlit UI)**
```bash
streamlit run frontend/ui.py
```

### **Option 2: Developer Mode (FastAPI Backend)**
```bash
uvicorn main:app --reload
```

---

## How the RAG Works (The Nerd Stuff)

Here's the prompt template that makes the magic happen:

```
You are a helpful AI assistant. Based only on the following video transcript, answer the user's question accurately.

Transcript:
<<<insert retrieved chunks>>>

Question:
<<<user question>>>

Answer:
```

---

## What You'll Need

Check out `requirements.txt` for the full dependency list. This version uses the latest compatible libraries, but if you want to lock everything down tight:

```bash
pip freeze > requirements.txt
```

---

## Legal Stuff

MIT License - basically means you can do whatever you want with this, just give us a shout-out!

---

## Shout Outs

Built with love by the open source community

Powered by these amazing technologies:
- **LangChain** - The RAG framework that makes it all possible
- **OpenAI GPT** - The brains behind the answers
- **FAISS** - Lightning-fast similarity search
- **Streamlit / FastAPI** - Making it look good and work fast
- **YouTube Transcript API** - Getting us the content we need

---