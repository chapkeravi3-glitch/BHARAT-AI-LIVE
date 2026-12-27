class AIDirector:

    def __init__(self):
        self.name = "BHARAT AI LIVE Director"
        self.status = "READY"

    def create_show(self, topic, duration, language):

        show = {
            "topic": topic,
            "duration": duration,
            "language": language,
            "status": "PLANNED"
        }

        print("\n===== AI DIRECTOR =====")
        print("Show:", show["topic"])
        print("Duration:", show["duration"], "minutes")
        print("Language:", show["language"])
        print("Status:", show["status"])

        return show


if __name__ == "__main__":

    director = AIDirector()

    director.create_show(
        topic="Space Exploration",
        duration=120,
        language="Hindi"
    )
