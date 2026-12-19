# SocialMirror AI

SocialMirror AI is an AI-assisted communication intelligence app. A user enters a message, receives an estimated emotional tone and communication-style classification, and can request a rewrite in a professional, friendly, or diplomatic style.

## Features
- Emotion classification with a pretrained Hugging Face model.
- Zero-shot communication-style estimation.
- Message rewriting with a pretrained text-generation model.
- Input validation, clear model errors, and a Streamlit interface.
- No login, database, or message-history feature.

## Models
- Emotion: `j-hartmann/emotion-english-distilroberta-base`
- Style: `cross-encoder/nli-deberta-v3-small`
- Rewrite: `google/flan-t5-small`

Model availability depends on Hugging Face Inference Providers and account access. The app uses hosted inference so PyTorch does not need to run on the local Windows machine. A Hugging Face token with Inference Providers access is required.

## Run locally (PowerShell)
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
$env:HF_TOKEN="hf_your_token_here"
$env:PYTHONPATH="src"
py -m streamlit run app.py
```

If the environment already exists, do not recreate it; just activate it and install the updated requirements.

## Tests
```powershell
$env:PYTHONPATH="src"
py -m pytest -v
```
Tests use fake model gateways and do not require a token or live model calls.

## Important limitations
- English-only initial version.
- Emotion and communication-style outputs are estimates, not diagnoses or guarantees of recipient reaction.
- Review generated text before sending; a model may alter nuance.
- Text is sent to the hosted inference provider when a model action is run. This app itself does not save messages or create message history.
- The selected models may not all be available through the same Inference Provider. If a model is unavailable, the UI reports an error rather than fabricating a result.

## Project structure
```text
app.py
src/socialmirror/
  analyzer.py
  emotion.py
  exceptions.py
  model_gateway.py
  rewriter.py
  service.py
  validator.py
tests/
```
