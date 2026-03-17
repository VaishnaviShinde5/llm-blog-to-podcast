# 📰 ➡️ 🎙️ Blog to Podcast Agent

An AI-powered application that converts any blog post into a podcast episode.

This project uses **Streamlit for the frontend**, **Large Language Models (LLMs) for summarization**, and **ElevenLabs for text-to-speech audio generation**. Users simply provide a blog URL, and the system scrapes the blog content, generates a conversational summary, and converts it into a podcast.

---

# 🚀 Features

### 🔎 Blog Scraping

* Extracts blog content from a provided URL using **Python (Requests + BeautifulSoup)**.
* Automatically collects the main text from blog paragraphs.

### 🧠 LLM-Based Summarization

* Uses a **Large Language Model (LLM)** to summarize the blog.
* Generates a **concise and conversational summary** suitable for podcast narration.

### 🎙️ Podcast Generation

* Converts the generated summary into **natural-sounding speech** using the **ElevenLabs API**.

### 🖥️ Interactive Dashboard

* Built with **Streamlit** for a clean and interactive UI.
* Users can:

  * Enter API keys securely
  * Paste a blog URL
  * Generate and download the podcast audio

---

# ⚙️ How the System Works

The application follows a simple AI pipeline:

1. **User Input**

   * The user provides a blog URL.

2. **Content Extraction**

   * Python scrapes the blog page and extracts paragraph text.

3. **LLM Processing**

   * The extracted content is sent to an **LLM** which generates a podcast-style summary.

4. **Audio Generation**

   * The summary is converted to speech using **ElevenLabs Text-to-Speech API**.

5. **Output**

   * The generated podcast audio is played in the app and can also be downloaded.

---

# 🧰 Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **LLM:** GPT-based model (via API)
* **Web Scraping:** Requests + BeautifulSoup
* **Voice Generation:** ElevenLabs API

---

# 📋 Requirements

### 1️⃣ API Keys

You will need the following API key:

* **ElevenLabs API Key**
  https://elevenlabs.io

*(Optional depending on configuration)*

* **LLM API Key** for summarization

---

### 2️⃣ Python Version

Python **3.8 or higher**

---

# 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/blog-to-podcast-agent
cd blog-to-podcast-agent
```

Install required packages:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install streamlit requests beautifulsoup4 elevenlabs
```

---

# ▶️ Running the Application

Start the Streamlit app:

```bash
streamlit run blog_to_podcast_agent.py
```

---

# 🧑‍💻 How to Use

1. Launch the application.
2. Enter your **API keys** in the sidebar.
3. Paste a **blog URL** into the input field.
4. Click **🎙️ Generate Podcast**.
5. Listen to the generated podcast or **download the audio file**.

---

# 📌 Example Use Case

Input Blog:

```
https://medium.com/.../example-blog
```

Output:

* AI-generated blog summary
* Podcast audio narration of the summary

---

# 🔮 Future Improvements

* Support for **multiple voices**
* **Long-form podcast generation**
* **Multilingual podcast creation**
* **RSS feed support for blogs**
* **Auto publishing podcasts**

---

# 👩‍💻 Author

**Vaishnavi Shinde**

Machine Learning & AI Enthusiast
Interested in **LLMs, Cloud AI systems, and AI-powered applications**

---

# ⭐ If you like this project

Give the repository a ⭐ on GitHub!
