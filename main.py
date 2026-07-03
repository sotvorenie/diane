import speech_recognition as sr
import os


def pc_off():
    os.system("shutdown /s /t 1")


class DianaFifine:
    def __init__(self):
        self.microphone = sr.Microphone()
        self.recognizer = sr.Recognizer()
        print("🎚️ Калибрую микрофон...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✅ Микрофон готов!")

        self.conversation_count = 0
        self.diane_names = ['диана', 'диан']
        self.timer = None

        self.commands = {
            pc_off: ['выруби пк', 'отруби пк', 'выключи комп', 'выключи компьютер', 'выруби комп', 'отключи компьютер']
        }

    def listen(self):
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(source, timeout=10)
            return self.recognizer.recognize_google(audio, language='ru-RU').lower()
        except Exception as err:
            print(err)
            return None

    def run(self):
        while True:
            text = self.listen()
            if not text:
                continue

            for action, phrases in self.commands.items():
                if any(phrase in text for phrase in phrases) and any(name in text for name in self.diane_names):
                    action()
                    break


if __name__ == "__main__":
    diana = DianaFifine()
    diana.run()
