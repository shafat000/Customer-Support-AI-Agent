from pathlib import Path
from openai import OpenAI

client = OpenAI()


def speech_to_text(audio_path: str) -> str:
    """Transcribe audio file to text using Whisper."""
    with open(audio_path, "rb") as f:
        transcript = client.audio.transcriptions.create(model="whisper-1", file=f)
    return transcript.text


def text_to_speech(text: str, output_path: str = "response.mp3") -> str:
    """Convert text response to speech and save to file."""
    response = client.audio.speech.create(model="tts-1", voice="alloy", input=text)
    response.stream_to_file(output_path)
    return output_path
