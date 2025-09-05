# This file looks for new folders inside user uploads and converts them to reel if they are not already converted.

import os
import time
from text_to_audio import text_to_speech_file

def text_to_audio(folder):
    print("TTA -", folder)
    with open(f"user_uploads/{folder}/desc.txt", "r") as f:
        text = f.read()
    print(text, folder)
    # text_to_speech_file(text, folder)

def create_reel(folder):
    print("CRA -", folder)

if __name__ == "__main__":
    while True:
        print("Processing...")
        with open("done.txt","r") as f:
            done_folders = f.readlines()
        done_folders = [folder.strip() for folder in done_folders]
        folders = os.listdir("user_uploads")
        # print(f"Done folders: {done_folders}")
        for folder in folders:
            if (folder not in done_folders):
                text_to_audio(folder) # Generate the audio.mp3 from desc.txt
                create_reel(folder) # Convert the images and audio.mp3 into a reel
                with open("done.txt", "a") as f:
                    f.write(folder + "\n")
        time.sleep(5)            