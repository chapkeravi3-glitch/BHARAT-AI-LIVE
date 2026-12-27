import os
import subprocess


class VideoManager:

    def create_video(self, audio_file, image_file, output_file):

        if not os.path.exists(audio_file):
            print("Audio file missing")
            return False

        if not os.path.exists(image_file):
            print("Image file missing")
            return False

        command = [
            "ffmpeg",
            "-y",
            "-loop", "1",
            "-i", image_file,
            "-i", audio_file,
            "-c:v", "libx264",
            "-tune", "stillimage",
            "-c:a", "aac",
            "-shortest",
            "-pix_fmt", "yuv420p",
            output_file
        ]

        try:
            subprocess.run(command, check=True)
            print("Video created:", output_file)
            return True

        except subprocess.CalledProcessError as error:
            print("Video creation failed:", error)
            return False


if __name__ == "__main__":
    print("BHARAT AI VIDEO MANAGER READY")
