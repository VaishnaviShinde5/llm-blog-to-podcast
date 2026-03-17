import os
from uuid import uuid4
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.openai import OpenAIChat
from agno.tools.firecrawl import FirecrawlTools
from elevenlabs import ElevenLabs
import streamlit as st

# Page Config
st.set_page_config(
    page_title="Blog to Podcast AI",
    page_icon="🎙️",
    layout="centered"
)

# Custom CSS (for clean UI)
st.markdown("""
<style>
.main-title {
    font-size: 2.5rem;
    font-weight: bold;
    text-align: center;
}
.sub-text {
    text-align: center;
    color: grey;
    margin-bottom: 20px;
}
.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">📰 ➡️ 🎙️ Blog to Podcast AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-text">Convert any blog into an AI-generated podcast using LLM + Voice AI</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🔑 API Configuration")
    openai_key = st.text_input("OpenAI API Key", type="password")
    elevenlabs_key = st.text_input("ElevenLabs API Key", type="password")
    firecrawl_key = st.text_input("Firecrawl API Key", type="password")

    st.markdown("---")
    st.info("💡 Enter your API keys securely. They are not stored.")

# Main Input Card
st.markdown("### 🔗 Enter Blog URL")
url = st.text_input("Paste your blog link here...", placeholder="https://medium.com/...")

# Button
generate = st.button("🎙️ Generate Podcast", disabled=not all([openai_key, elevenlabs_key, firecrawl_key]))

# Process
if generate:
    if not url.strip():
        st.warning("⚠️ Please enter a valid blog URL")
    else:
        with st.spinner("🚀 Processing... Scraping + AI + Audio generation..."):
            try:
                # Set API keys
                os.environ["OPENAI_API_KEY"] = openai_key
                os.environ["FIRECRAWL_API_KEY"] = firecrawl_key

                # Agent
                agent = Agent(
                    name="Blog Summarizer",
                    model=OpenAIChat(id="gpt-4o"),
                    tools=[FirecrawlTools()],
                    instructions=[
                        "Scrape the blog URL and create a concise, engaging summary (max 2000 characters) suitable for a podcast.",
                        "The summary should be conversational and capture the main points."
                    ],
                )

                # Run agent
                response: RunOutput = agent.run(f"Scrape and summarize this blog for a podcast: {url}")
                summary = response.content if hasattr(response, 'content') else str(response)

                if summary:
                    st.success("✅ Summary generated successfully!")

                    # ElevenLabs
                    client = ElevenLabs(api_key=elevenlabs_key)
                    audio_generator = client.text_to_speech.convert(
                        text=summary,
                        voice_id="JBFqnCBsd6RMkjVDRZzb",
                        model_id="eleven_multilingual_v2"
                    )

                    audio_bytes = b"".join([chunk for chunk in audio_generator if chunk])

                    # Output Section
                    st.markdown("### 🎧 Your Podcast")
                    st.audio(audio_bytes, format="audio/mp3")

                    st.download_button(
                        "⬇️ Download Podcast",
                        audio_bytes,
                        "podcast.mp3",
                        "audio/mp3"
                    )

                    # Expandable summary
                    with st.expander("📄 View Generated Summary"):
                        st.write(summary)

                else:
                    st.error("❌ Failed to generate summary")

            except Exception as e:
                st.error(f"❌ Error: {e}")