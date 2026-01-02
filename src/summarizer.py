from sentence_transformers import SentenceTransformer
from transformers import pipeline


model = SentenceTransformer("all-MiniLM-L6-v2")
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")


def summarize_transcript(transcript):
    max_chunk = 1024
    chunks = [transcript[i:i+max_chunk] for i in range(0, len(transcript), max_chunk)]

    summaries = []
    for chunk in chunks:
        if len(chunk) > 50:
            summary = summarizer(chunk, max_length=150, min_length=50, do_sample=False)
            summaries.append(summary[0]['summary_text'])

    final_summary = ' '.join(summaries)

    if len(summaries) > 1 and len(final_summary) > 200:
        final_summary = summarizer(final_summary, max_length=200, min_length=100, do_sample=False)[0]['summary_text']

    return final_summary
