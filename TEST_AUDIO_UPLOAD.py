#!/usr/bin/env python
"""
Test Audio Upload with FFmpeg - Run this to verify everything works!
"""
import subprocess
import time
import requests
import sys
import json
from pathlib import Path
import numpy as np
import soundfile as sf
import io
import uuid

print("=" * 70)
print("SwaraAI Audio Upload Test (FFmpeg Enabled)")
print("=" * 70)

# Check if backend is running
print("\n[1] Checking if backend is running on port 17493...")
try:
    health = requests.get('http://localhost:17493/health', timeout=3).json()
    print(f"[OK] Backend is running")
    print(f"    GPU: {health['gpu_type']}")
except:
    print("[FAIL] Backend not running!")
    print("\nPlease start backend first:")
    print("  cd codebase\\backend")
    print("  python -m uvicorn source.main:app --port 17493")
    sys.exit(1)

# Create profile
print("\n[2] Creating voice profile...")
try:
    profile_resp = requests.post(
        'http://localhost:17493/profiles',
        json={'name': f'TestVoice_{str(uuid.uuid4())[:8]}', 'description': 'FFmpeg test'},
        timeout=10
    )
    profile_id = profile_resp.json()['id']
    print(f"[OK] Profile created: {profile_id}")
except Exception as e:
    print(f"[FAIL] {e}")
    sys.exit(1)

# Create test audio
print("\n[3] Creating test audio file (3 seconds)...")
try:
    sr = 16000
    duration = 3
    t = np.linspace(0, duration, int(sr * duration))
    # Create audio with voice-like frequencies
    audio_data = (
        0.5 * np.sin(2 * np.pi * 200 * t) +  # 200 Hz
        0.3 * np.sin(2 * np.pi * 400 * t) +  # 400 Hz
        0.2 * np.sin(2 * np.pi * 600 * t)    # 600 Hz
    ) / 2

    wav_buffer = io.BytesIO()
    sf.write(wav_buffer, audio_data, sr, format='WAV')
    wav_buffer.seek(0)
    print(f"[OK] Test audio created")
    print(f"    Duration: 3.0 seconds")
    print(f"    Sample rate: 16000 Hz")
    print(f"    RMS: {np.sqrt(np.mean(audio_data**2)):.4f}")
except Exception as e:
    print(f"[FAIL] {e}")
    sys.exit(1)

# Upload audio
print("\n[4] Uploading audio to backend...")
try:
    files = {'file': ('test.wav', wav_buffer, 'audio/wav')}
    data = {
        'name': 'Test Sample',
        'reference_text': 'This is a test recording for voice cloning'
    }

    sample_resp = requests.post(
        f'http://localhost:17493/profiles/{profile_id}/samples',
        files=files,
        data=data,
        timeout=60
    )

    if sample_resp.status_code == 200:
        sample = sample_resp.json()
        print(f"[SUCCESS] Audio uploaded and validated!")
        print(f"    Sample ID: {sample.get('id', 'N/A')}")
        print(f"    Sample name: {sample.get('name', 'N/A')}")
        print(f"\n✓ Everything is working! You can now record audio in the app.")
    else:
        error = sample_resp.json()
        detail = error.get('detail', 'Unknown error')
        print(f"[FAILED] Status {sample_resp.status_code}")
        print(f"    Error: {detail}")
        print(f"\nTroubleshooting:")
        print(f"  1. Check backend logs for detailed error")
        print(f"  2. Make sure FFmpeg is in PATH: ffmpeg -version")
        print(f"  3. Restart backend: python -m uvicorn source.main:app --port 17493")
        sys.exit(1)

except requests.exceptions.Timeout:
    print("[FAIL] Request timed out")
    print("The backend might be slow or not responding")
    sys.exit(1)
except Exception as e:
    print(f"[FAIL] {type(e).__name__}: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("Test Complete!")
print("=" * 70)
print("\nNext steps:")
print("1. Start frontend: npm run dev (in codebase/frontend/source)")
print("2. Create a voice profile in the UI")
print("3. Record your voice (2-3 seconds)")
print("4. Upload audio - should work now with FFmpeg!")
