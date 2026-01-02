# YouTube Video Summarizer

A CLI tool that automatically generates concise summaries of YouTube videos by extracting transcripts and summarize it.

## Purpose

Time is valuable, especially for developers and students who want to stay current with technical talks, tutorials, and conference presentations. This tool solves the problem of video backlog by providing quick, accurate summaries of YouTube content, enabling informed decisions about which videos warrant full viewing.

## Features

- Extract transcripts from any YouTube video with captions enabled
- Generate AI-powered summaries using local models (no API keys required)
- Simple command-line interface
- Support for multiple YouTube URL formats
- Privacy-focused: all processing happens locally

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py <youtube_url>
```

Example:
```bash
python main.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## Requirements

- Python 3.8+
- Internet connection
- 2GB+ RAM for model loading

## Technical Stack

- youtube-transcript-api: Transcript extraction
- SentenceTransformer (all-MiniLM-L6-v2): Embeddings
- BART: Text summarization
- PyTorch: Model inference

## Limitations

- Only works with videos that have transcripts enabled
- First run downloads models (approximately 1.5GB)
- Summary quality depends on transcript accuracy
