import whisper


def audio_prompt():
    stt_model = whisper.load_model("base")
    result = stt_model.transcribe("sample.wav")
    return result["text"]


print(audio_prompt())
