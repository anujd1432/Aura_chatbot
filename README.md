<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7C6CF6,50:4CD9C0,100:5C9EDB&height=220&section=header&text=AURA&fontSize=80&fontColor=ffffff&fontAlignY=38&desc=Mood-Adaptive%20Conversational%20AI&descAlignY=58&descSize=20&animation=fadeIn" width="100%"/>

<br/>

<a href="#">
  <img src="https://readme-typing-svg.demolab.com?font=Space+Grotesk&size=22&duration=2500&pause=800&color=7C6CF6&center=true&vCenter=true&width=650&lines=One+assistant.+Many+moods.;Professional+%7C+Funny+%7C+Sad+%7C+Angry+%7C+Custom;Powered+by+LangChain+%2B+Groq+%2B+Mistral;Built+with+%F0%9F%92%9C+by+Anuj+Dubey" alt="Typing SVG" />
</a>

<br/><br/>

<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white" />
  <img src="https://img.shields.io/badge/Mistral%20AI-FF7000?style=for-the-badge&logo=mistralai&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/github/stars/anujd1432/aura-chatbot?style=for-the-badge&color=7C6CF6&labelColor=0B0C14" />
  <img src="https://img.shields.io/github/forks/anujd1432/aura-chatbot?style=for-the-badge&color=4CD9C0&labelColor=0B0C14" />
  <img src="https://img.shields.io/github/license/anujd1432/aura-chatbot?style=for-the-badge&color=5C9EDB&labelColor=0B0C14" />
  <img src="https://img.shields.io/badge/status-active-success?style=for-the-badge&labelColor=0B0C14" />
</p>

</div>

<br/>

## ✨ Overview

**AURA** is a mood-adaptive AI chatbot built with **LangChain**, **Streamlit**, and **Groq / Mistral** LLMs. Instead of one fixed personality, AURA lets you switch between distinct conversational moods on the fly — each with its own tone, system prompt, and accent color — all wrapped in a dark glassmorphism UI.

> Same brain, different mood. Ask it a question when it's "Angry" and watch the tone completely flip — while the answer stays accurate.

<br/>

<div align="center">
<img src="https://raw.githubusercontent.com/anujd1432/aura-chatbot/main/assets/demo-placeholder.png" width="85%" alt="AURA demo screenshot" />

<sub>📸 Replace this with a real screenshot/GIF of your running app — see <a href="<img width="1881" height="944" alt="Screenshot 2026-07-31 190926_edited" src="https://github.com/user-attachments/assets/438cf7e9-8ccd-49fa-bae9-3d4fb9cc2ba6" />
">Adding Screenshots</a> below.</sub>
</div>

<br/>

## 🧠 Features

<table>
<tr>
<td width="50%" valign="top">

### 🎭 Mood-Adaptive Personalities
Switch instantly between **Professional**, **Funny**, **Sad**, **Angry**, or write your own **Custom** system prompt — each mood has its own accent color and tone.

### 🔀 Multi-Model Support
Swap between **Groq (Llama-3.3-70B, GPT-OSS-120B)** and **Mistral Small** without touching a single line of code.

### 🎛️ Full Control Panel
Live sliders for **temperature** and **max tokens**, right from the sidebar.

</td>
<td width="50%" valign="top">

### 💬 Persistent Chat Memory
Full conversation context is retained across turns using LangChain message history.

### 📤 Export Conversations
Download any chat session as a clean `.txt` transcript in one click.

### 🎨 Dark Glassmorphism UI
Custom-built with animated gradients, glass-blur chat bubbles, and mood-reactive accent colors.

</td>
</tr>
</table>

<br/>

## 🖥️ Tech Stack

<div align="center">

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit + Custom CSS (glassmorphism, gradients, animations) |
| **Orchestration** | LangChain (`langchain-core`) |
| **LLM Providers** | Groq (`llama-3.3-70b-versatile`, `gpt-oss-120b`) · Mistral (`mistral-small`) |
| **Memory** | LangChain message-based session memory |
| **Environment** | `python-dotenv` for API key management |

</div>

<br/>

## 📁 Project Structure

```
aura-chatbot/
│
├── app.py                 # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not committed)
├── assets/                 # Screenshots / GIFs for README
└── README.md
```

<br/>

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/anujd1432/aura-chatbot.git
cd aura-chatbot
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API keys
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
MISTRAL_API_KEY=your_mistral_api_key_here
```

### 5. Run the app
```bash
streamlit run app.py
```

The app will open automatically at **`http://localhost:8501`** 🎉

<br/>

## 🎭 Mood Reference

<div align="center">

| Mood | Emoji | Vibe |
|---|:---:|---|
| Professional | 🤖 | Sharp, precise, courteous |
| Funny | 😄 | Witty, playful, still helpful |
| Sad | 😢 | Reflective, wistful, gentle |
| Angry | 😠 | Blunt, brisk, no-nonsense |
| Custom | 🎭 | Whatever you write it to be |

</div>

<br/>

## 🖼️ Adding Your Own Screenshots

1. Run the app locally and take a screenshot or screen-recording (GIF) of a conversation.
2. Save it inside an `assets/` folder in your repo, e.g. `<img width="1881" height="944" alt="Screenshot 2026-07-31 190926_edited" src="https://github.com/user-attachments/assets/b6dfc19f-438b-4bf6-acfd-786dd57f6e30" />
` or `assets/demo.gif`.
3. Replace the placeholder image URL near the top of this README with:
   ```md
 <img width="1550" height="728" alt="Screenshot 2026-07-31 191117_edited" src="https://github.com/user-attachments/assets/f561f776-6d9d-44d9-87f3-78f6c43dfc79" />

   ```

<br/>

## 🗺️ Roadmap

- [ ] Voice input/output support
- [ ] Streaming token-by-token responses
- [ ] Multi-session chat history (save/load conversations)
- [ ] Additional mood presets (Sarcastic, Motivational, Formal-Academic)
- [ ] Deploy to Streamlit Community Cloud

<br/>

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the project
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

<br/>

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.

<br/>

## 📬 Connect

<div align="center">

<a href="https://github.com/anujd1432">
  <img src="https://img.shields.io/badge/GitHub-anujd1432-181717?style=for-the-badge&logo=github&logoColor=white" />
</a>

<br/><br/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:5C9EDB,50:4CD9C0,100:7C6CF6&height=100&section=footer" width="100%"/>

</div>
