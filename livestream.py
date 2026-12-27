import subprocess


class LiveStream:

    def start_live(self, video_file, stream_url):

        command = [
            "ffmpeg",
            "-re",
            "-stream_loop", "-1",
            "-i", video_file,
            "-c", "copy",
            "-f", "flv",
            stream_url
        ]

        print("BHARAT AI LIVE STARTING...")

        try:
            subprocess.run(command, check=True)

        except KeyboardInterrupt:
            print("LIVE STOPPED")

        except subprocess.CalledProcessError:
            print("LIVE STREAM ERROR")


if __name__ == "__main__":
    print("BHARAT AI LIVE ENGINE READY")
