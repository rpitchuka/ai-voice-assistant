from gtts import gTTS

text = "Reciepe for coconut chutney!"
tts = gTTS(text = text, lang = "en")
tts.save("sample.wav")