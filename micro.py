import asyncio
import edge_tts
import os

async def generate_audio():
    os.makedirs("output", exist_ok=True)

    text = text = text = """
Artificial intelligence is changing industries, automating processes,
and creating new opportunities in data science and machine learning.
""" 



    communicate = edge_tts.Communicate(
        text,
        voice="en-US-JennyNeural"
    )

    await communicate.save("output/edge_output_file.mp3")

    print("Audio saved to output/edge_output_file.mp3")


# 👇 Call async function properly
if __name__ == "__main__":
    asyncio.run(generate_audio())
