import whisper
import gradio as gr
from pydub import AudioSegment
import os

model = whisper.load_model("tiny")

def convert_to_wav(file_path):
    audio = AudioSegment.from_file(file_path)
    wav_path = file_path.replace(".mp3", ".wav")
    audio.export(wav_path, format="wav")
    return wav_path

def transcribe(audio):
    if audio is None:
        return "Please provide audio input."
    if audio.endswith(".mp3"):
        audio = convert_to_wav(audio)
    result = model.transcribe(audio)
    return result["text"]

gr.Interface(
    fn=transcribe,
    inputs=[gr.Audio(sources=["microphone", "upload"], label="🎙️ Speak or Upload Audio")],
    outputs=[gr.Textbox(label="📝 Transcribed Text")],
    title="🎧 Whisper Audio Transcription",
    description="Transcribe audio into text using Whisper (tiny model).",
    allow_flagging="never"
).launch()
