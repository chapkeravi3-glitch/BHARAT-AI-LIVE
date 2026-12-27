class AIPresenter:

    def __init__(self):
        self.name = "BHARAT AI PRESENTER"

    def create_script(self, topic, research):

        script = []

        script.append(
            f"नमस्कार दोस्तों! BHARAT AI LIVE में आपका स्वागत है।"
        )

        script.append(
            f"आज हम एक बहुत ही रोचक विषय {topic} पर चर्चा करेंगे।"
        )

        for item in research:

            title = item.get("title", "")
            information = item.get("information", "")

            if information:

                script.append(
                    f"अब बात करते हैं {title} की।"
                )

                script.append(information[:1200])

        script.append(
            "दोस्तों, आज के इस कार्यक्रम में हमारे साथ बने रहने के लिए धन्यवाद।"
        )

        return "\n\n".join(script)


if __name__ == "__main__":

    presenter = AIPresenter()

    sample_research = [
        {
            "title": "अंतरिक्ष की खोज",
            "information": "अंतरिक्ष में अरबों आकाशगंगाएँ मौजूद हैं।"
        }
    ]

    output = presenter.create_script(
        "अंतरिक्ष की रहस्यमयी दुनिया",
        sample_research
    )

    print(output)
