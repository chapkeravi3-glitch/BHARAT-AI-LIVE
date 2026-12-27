from director import AIDirector
from researcher import AIResearcher
from presenter import AIPresenter
from moderator import AIModerator
from voice import AIVoice

import asyncio


class BharatAILive:

    def __init__(self):
        self.director = AIDirector()
        self.researcher = AIResearcher()
        self.presenter = AIPresenter()
        self.moderator = AIModerator()
        self.voice = AIVoice()

    async def start(self, topic):

        print("BHARAT AI LIVE STARTING")

        self.director.create_show(
            topic, 120, "Hindi"
        )

        research = self.researcher.research(topic)

        if not research:
            print("Research unavailable. Stopping.")
            return

        script = self.presenter.create_script(
            topic, research
        )

        print("\nAI PRESENTER SCRIPT:")
        print(script)

        await self.voice.speak(script)

        print("\nBHARAT AI LIVE CONTENT READY")


if __name__ == "__main__":

    ai = BharatAILive()

    asyncio.run(
        ai.start("अंतरिक्ष की रहस्यमयी दुनिया")
    )
