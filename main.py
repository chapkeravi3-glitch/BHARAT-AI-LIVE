from datetime import datetime

PROJECT_NAME = "BHARAT AI LIVE"
VERSION = "0.1"

def show_dashboard():
    print("=" * 40)
    print(PROJECT_NAME)
    print("Universal AI Broadcasting Agent")
    print("=" * 40)

    print("Version:", VERSION)
    print("System Time:", datetime.now())
    print("\nAvailable Modules:")

    modules = [
        "AI Director",
        "AI Researcher",
        "AI Presenter",
        "AI Video Manager",
        "AI Moderator"
    ]

    for module in modules:
        print("[WAITING]", module)

    print("\nBHARAT AI LIVE system initialized!")

if __name__ == "__main__":
    show_dashboard()
