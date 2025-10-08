from transformers import pipeline

# Load summarizer using PyTorch (not TensorFlow)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", framework="pt")

def summarize_text(text):
    # Truncate if too long (BART limit is ~1024 tokens)
    if len(text) > 1024:
        text = text[:1024]
    summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
    return summary[0]['summary_text']
