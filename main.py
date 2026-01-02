import sys
from src.extractor import extract_video_id, get_transcript
from src.summarizer import summarize_transcript


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <youtube_url>")
        sys.exit(1)

    url = sys.argv[1]

    try:
        video_id = extract_video_id(url)
        transcript = get_transcript(video_id)
        summary = summarize_transcript(transcript)
        print(summary)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
