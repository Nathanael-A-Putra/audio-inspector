# Audio Inspector

A small Python script that prints the technical details of an audio file: name, format, subtype, sample rate, channel count, frames and duration.

## Install

Requires Python 3.

    python3 -m venv venv
    source venv/bin/activate
    python -m pip install soundfile

These commands are for Mac and Linux.

## Run

    python inspect_audio.py

Type or drag in the path to an audio file, then press Enter.

## Example output

    --- AUDIO FILE INSPECTION ---
    filename: test tone.wav
    format: WAV
    subtype: PCM_24
    sample_rate: 48000
    channels: 2
    frames: 96000
    duration_seconds: 2.0
