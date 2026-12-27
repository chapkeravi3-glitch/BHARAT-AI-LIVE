import config

class BharatDashboard:

    def show(self):

        print("=" * 45)
        print("       BHARAT AI LIVE 🇮🇳")
        print("    UNIVERSAL AI BROADCASTING")
        print("=" * 45)

        print("Version:", config.VERSION)
        print("Language:", config.LANGUAGE)
        print("Duration:", config.DEFAULT_DURATION)

        print("\nAI AGENT STATUS")

        agents = [
            "AI Director",
            "AI Researcher",
            "AI Presenter",
            "AI Moderator",
            "AI Voice",
            "Video Manager",
            "LiveStream"
        ]

        for agent in agents:
            print("[READY]", agent)

        print("\nBroadcast Platform:",
              config.STREAM_PLATFORM)

        print("Automatic Streaming:",
              config.AUTO_STREAM)

        print("\nBHARAT AI LIVE DASHBOARD READY")


if __name__ == "__main__":
    dashboard = BharatDashboard()
    dashboard.show()
