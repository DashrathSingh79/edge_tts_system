
def main():
    print("Hello from edge-tts!")


if __name__ == "__main__":
    main()
from gtts import gTTS

import os
## create folder for audio files
os.makedirs("output", exist_ok=True)

text = (" Hey I am a text to speech converter")
tts = gTTS(text=text, lang='en',tld='co.in')
file_path ="output/testvoice11.mp3"
tts.save(file_path)
print("Audio file has been saved in the output folder as :", file_path)

