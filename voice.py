import asyncio
import edge_tts


class AIVoice:

    def __init__(self):
        self.voice = "hi-IN-MadhurNeural"

    async def speak(self, text, filename="bharat_live.mp3"):

        communication = edge_tts.Communicate(
            text,
            self.voice
        )

        await communication.save(filename)

        print("Audio created:", filename)


if __name__ == "__main__":

    ai = AIVoice()

    text = (
        "नमस्कार दोस्तों! "
        "BHARAT AI LIVE में आपका स्वागत है। "
        "आज हम अंतरिक्ष की रहस्यमयी दुनिया की यात्रा करेंगे।"
    )

    asyncio.run(ai.speak(text))
