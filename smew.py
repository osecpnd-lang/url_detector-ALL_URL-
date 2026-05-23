from piper import PiperVoice
import wave

# Загружаем модель
voice = PiperVoice.load("путь/к/модели/ru_RU-ruslan-medium.onnx", 
                         config_path="путь/к/модели/ru_RU-ruslan-medium.onnx.json")

# Генерируем аудио в файл
with wave.open("output.wav", "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(22050)
    voice.synthesize("Привет, сенпай! Как дела?", wf)

# А потом проигрывай этот wav своими средствами