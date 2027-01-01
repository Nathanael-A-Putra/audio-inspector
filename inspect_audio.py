"""Print the technical details of an audio file."""
from pathlib import Path

import soundfile as sf


def inspect_audio(file_path):
    """Return a dictionary of metadata for one audio file."""
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    info = sf.info(str(file_path))

    return {
        "filename": file_path.name,
        "format": info.format,
        "subtype": info.subtype,
        "sample_rate": info.samplerate,
        "channels": info.channels,
        "frames": info.frames,
        "duration_seconds": round(info.duration, 2),
    }


if __name__ == "__main__":
    audio_file = input("Enter audio file path: ")
    # Tidy up paths dragged into the terminal (quotes, escaped spaces).
    audio_file = audio_file.strip().strip("'\"").replace("\\ ", " ")

    try:
        result = inspect_audio(audio_file)

        print("\n--- AUDIO FILE INSPECTION ---")
        for key, value in result.items():
            print(f"{key}: {value}")

    except Exception as error:
        print(f"Error: {error}")
