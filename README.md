# Silly Bot — companion app

This is the working chat app for the "Build Your First AI Chatbot: Silly Bot" course
(Phase 3, Units 3.1–3.5). It's the real code behind the read-along snippets shown inside
the course.

## What's here

- `streamlit_app.py` — the whole app: a chat UI wired to Google's Gemini API, using the
  `gemini-3.5-flash` model.
- `requirements.txt` — the two packages the app needs: `streamlit` and `google-genai`.
- `.streamlit/secrets.toml.example` — shows the shape of the secrets file. Copy it to
  `.streamlit/secrets.toml` and put your real key there for local runs. That real file is
  gitignored — never commit it.

## 1. Get your own free API key

Go to Google AI Studio, sign in, and create a free API key (no credit card needed for the
free tier). See Unit 3.3 in the course for the walkthrough.

## 2. Run it locally (optional)

```
pip install -r requirements.txt
mkdir -p .streamlit
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# edit .streamlit/secrets.toml and paste in your real key
streamlit run streamlit_app.py
```

## 3. Personalize it

Open `streamlit_app.py` and edit `SYSTEM_INSTRUCTION` to the personality you wrote in
Phase 2 — give it a name, traits, a way of talking, and your safety rules.

## 4. Deploy it so others can use it

1. Push this folder to its own GitHub repository (Streamlit Community Cloud deploys
   straight from a GitHub repo).
2. On Streamlit Community Cloud, choose "New app" and point it at that repository,
   with `streamlit_app.py` as the entry point.
3. In the app's **Secrets** settings (in the Streamlit Cloud dashboard, not in your code),
   add:
   ```
   GEMINI_API_KEY = "your-real-key-here"
   ```
4. Deploy. You'll get a public link like `https://your-app-name.streamlit.app` — paste
   that into your Unit 3.6 submission.

## A note on the free tier

The free Gemini tier has a request-rate limit. If your bot suddenly says it's busy, that's
normal — wait a bit and try again, it's not broken.
