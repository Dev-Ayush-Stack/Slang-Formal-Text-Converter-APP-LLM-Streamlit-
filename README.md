# ✨ Slang to Formal Converter (Streamlit + LLM)

A simple AI-powered web app built using **Streamlit** and **LangChain** that rewrites text into different tones and dialects using an LLM (via Groq API).

---

## 🚀 Features

* Convert text into **Formal** or **Informal** tone
* Switch between **American** and **British** dialects
* Clean and structured **prompt engineering**
* Interactive **Streamlit UI**
* Uses **Groq API + LLM (gpt-oss-120b)** for fast inference

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **LangChain**
* **Groq API (OpenAI-compatible endpoint)**

---

## 📂 Project Structure

```bash
.
├── app.py                # Main Streamlit application
├── basi-schema.ipynb     # Jupyter notebook (experiments / schema / prompt testing)
├── requirements.txt      # Dependencies (pip)
├── pyproject.toml        # Poetry configuration (optional)
├── poetry.lock           # Locked dependencies (optional)
└── README.md             # Project documentation
```

---

## ⚙️ Installation & Setup

### 🔹 Option 1: Using pip (Traditional)

#### 1. Clone the repository

```bash
git clone https://github.com/your-username/slang-to-formal.git
cd slang-to-formal
```

#### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 🔹 Option 2: Using Poetry (Recommended for local development)

#### 1. Install Poetry (if not installed)

```bash
pip install poetry
```

#### 2. Install dependencies via Poetry

```bash
poetry install
```

#### 3. Activate virtual environment

```bash
poetry shell
```

#### 4. Run the app

```bash
streamlit run app.py
```

---

## 🔑 Get Your API Key

* Visit: https://console.groq.com/keys
* Generate your **Groq API Key**

---

## ▶️ Run the App

```bash
streamlit run app.py
```

App will run on:

```bash
http://localhost:8501
```

---

## 🧠 How It Works

1. User enters:

   * Text (max 700 words)
   * Desired **Tone**
   * Desired **Dialect**

2. Prompt is dynamically generated using **PromptTemplate**

3. Request is sent to:

   ```
   Groq API (OpenAI-compatible endpoint)
   ```

4. LLM rewrites the text accordingly and displays output

---

## 📓 About `basi-schema.ipynb`

This notebook is used for:

* Experimenting with **prompt templates**
* Testing **LLM responses**
* Understanding structured outputs
* Trying different configurations before integrating into the Streamlit app

It acts as a **development sandbox** for improving the core logic of the application.

---

## 🧾 Example

**Input:**

```bash
Hey bro, this stuff is kinda messy lol
```

**Output (Formal + British):**

```bash
Greetings, the provided text appears somewhat disorganised and requires refinement.
```

---

## ⚠️ Limitations

* Max input length: **700 words**
* Requires **manual API key input**
* Dependent on external LLM API

---

## 📌 Future Improvements

* Add **download option (TXT/PDF)**
* Save history of rewrites
* Add more tones (Professional, Friendly, Academic)
* Add more dialects (Australian, Indian English)
* Deploy on **Streamlit Cloud**

---

## 👨‍💻 Author

**Ayush Pandey**
AI/ML & Generative AI Enthusiast

🔗 Portfolio: https://portfolio-sandy-sigma-49.vercel.app

---

## ⭐ Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you would like to change.

---

## 📄 License

This project is open-source and available under the **MIT License**.

---
