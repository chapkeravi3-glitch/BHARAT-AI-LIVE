import json
import urllib.parse
import urllib.request


class AIResearcher:

    def research(self, topic, language="hi"):

        print("BHARAT AI RESEARCHER")
        print("Researching:", topic)

        url = (
            f"https://{language}.wikipedia.org/w/api.php?"
            + urllib.parse.urlencode({
                "action": "query",
                "generator": "search",
                "gsrsearch": topic,
                "gsrlimit": 5,
                "prop": "extracts",
                "exintro": 1,
                "explaintext": 1,
                "format": "json"
            })
        )

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "BharatAILive/0.1"}
        )

        try:
            with urllib.request.urlopen(
                request, timeout=20
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            pages = data.get("query", {}).get("pages", {})

            results = []

            for page in pages.values():
                results.append({
                    "title": page.get("title"),
                    "information": page.get("extract", ""),
                    "source": (
                        f"https://{language}.wikipedia.org/"
                        f"?curid={page.get('pageid')}"
                    )
                })

            return results

        except Exception as error:
            print("Research error:", error)
            return []


if __name__ == "__main__":

    ai = AIResearcher()

    results = ai.research("Space Exploration")

    for item in results:
        print("\n", item["title"])
        print(item["information"][:500])
        print(item["source"])
