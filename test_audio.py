#!/usr/bin/env python
"""
Test audio file compatibility and validation
"""
import sys
import os
from pathlib import Path

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# Test imports
print("Testing audio libraries...")
try:
    import numpy as np
    print("[OK] numpy")
except ImportError as e:
    print(f"[FAIL] numpy: {e}")
    sys.exit(1)

try:
    import soundfile as sf
    print("[OK] soundfile")
except ImportError as e:
    print(f"[FAIL] soundfile: {e}")
    sys.exit(1)

try:
    import librosa
    print("[OK] librosa")
except ImportError as e:
    print(f"[FAIL] librosa: {e}")
    print("  Install: pip install librosa")
    sys.exit(1)

print("\n" + "=" * 70)
print("Audio File Diagnostics")
print("=" * 70)

# Test 1: Create a test WAV file
print("\n[1] Creating test audio file...")
try:
    sample_rate = 16000
    duration = 3
    t = np.linspace(0, duration, int(sample_rate * duration))
    audio_data = (
        0.5 * np.sin(2 * np.pi * 200 * t) +
        0.3 * np.sin(2 * np.pi * 400 * t) +
        0.2 * np.sin(2 * np.pi * 600 * t)
    ) / 2

    test_wav = Path(os.path.expanduser("~/test_audio.wav"))
    sf.write(test_wav, audio_data, sample_rate)
    print(f"[OK] Test file created: {test_wav}")
    print(f"  Duration: {len(audio_data) / sample_rate:.2f}s")
    print(f"  Sample rate: {sample_rate} Hz")
except Exception as e:
    print(f"[FAIL] Error creating test file: {e}")
    sys.exit(1)

# Test 2: Test librosa.load()
print("\n[2] Testing librosa.load()...")
try:
    audio, sr = librosa.load(str(test_wav), sr=24000, mono=True)
    print(f"[OK] librosa loaded successfully")
    print(f"  Shape: {audio.shape}")
    print(f"  Sample rate: {sr} Hz")
    print(f"  Duration: {len(audio) / sr:.2f}s")
    print(f"  RMS: {np.sqrt(np.mean(audio**2)):.4f}")
except Exception as e:
    print(f"[FAIL] librosa.load failed: {type(e).__name__}: {e}")
    sys.exit(1)

# Test 3: Test audio validation function
print("\n[3] Testing audio validation...")
sys.path.insert(0, '/g/swaraai/codebase/backend')
try:
    from source.utils.audio import validate_reference_audio
    is_valid, error_msg = validate_reference_audio(str(test_wav))
    if is_valid:
        print("[OK] Audio validation passed")
    else:
        print(f"[FAIL] Audio validation failed: {error_msg}")
except Exception as e:
    print(f"[FAIL] Validation error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

# Test 4: Check audio file on disk
print("\n[4] Checking recorded audio file...")
recorded_files = list(Path("/g/swaraai/codebase/backend/data").glob("*.wav"))
if recorded_files:
    print(f"Found {len(recorded_files)} WAV files:")
    for wav_file in recorded_files[-3:]:  # Last 3 files
        try:
            audio, sr = librosa.load(str(wav_file), sr=24000, mono=True)
            duration = len(audio) / sr
            rms = np.sqrt(np.mean(audio**2))
            print(f"  - {wav_file.name}")
            print(f"    Duration: {duration:.2f}s, RMS: {rms:.4f}")

            is_valid, error_msg = validate_reference_audio(str(wav_file))
            if is_valid:
                print(f"    [OK] Valid for voice cloning")
            else:
                print(f"    [FAIL] Validation error: {error_msg}")
        except Exception as e:
            print(f"  - {wav_file.name}: Error loading - {e}")
else:
    print("No recorded audio files found")

print("\n" + "=" * 70)
print("Troubleshooting:")
print("=" * 70)
print("""
If audio validation fails:

1. **Audio too short** — Record for at least 2-3 seconds
2. **Audio too quiet** — Speak louder or increase microphone gain
3. **Audio clipping** — Reduce input volume (peaks > 0.99)
4. **Codec issues** — Browser's audio recorder may use incompatible codec
   Solution: Use Chrome/Edge (better codec support), or check:
   - Use .webm -> .wav converter
   - Try different browser

5. **File format issues** — Ensure it's valid WAV
   Test: python -c "import soundfile; print(soundfile.read('/path/to/file.wav')[0].shape)"
""")
