class AIModerator:

    def __init__(self):
        self.name = "BHARAT AI MODERATOR"

    def reply(self, comment, topic):

        comment = comment.strip()

        if not comment:
            return "कृपया अपना सवाल लिखें।"

        if len(comment) > 500:
            return "कृपया छोटा सवाल पूछें।"

        if any(word in comment.lower()
               for word in ["spam", "गाली"]):
            return "कृपया LIVE में सभ्य भाषा का उपयोग करें।"

        if "नमस्ते" in comment or "hello" in comment.lower():
            return "नमस्ते! BHARAT AI LIVE में आपका स्वागत है।"

        return (
            f"आपका सवाल मिला। हमारा आज का विषय {topic} है। "
            "हम इस सवाल पर चर्चा करेंगे।"
        )


if __name__ == "__main__":

    moderator = AIModerator()

    answer = moderator.reply(
        "नमस्ते",
        "अंतरिक्ष की दुनिया"
    )

    print("AI Reply:", answer)
