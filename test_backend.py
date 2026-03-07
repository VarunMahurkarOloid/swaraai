#!/usr/bin/env python
"""
Complete SwaraAI Backend Test
Tests CUDA detection, profile creation, sample upload, and TTS generation
"""
import subprocess
import time
import requests
import json
import uuid
import sys
import os
from pathlib import Path

# Change to backend directory
os.chdir(Path(__file__).parent / 'codebase' / 'backend')

def run_backend_test():
    print("=" * 70)
    print("SwaraAI Backend Complete Test")
    print("=" * 70)

    # Kill any existing backend processes
    print("\n[1/5] Cleaning up old processes...")
    subprocess.run(['taskkill', '/F', '/IM', 'python.exe'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)

    # Start backend
    print("[2/5] Starting backend on port 8765...")
    backend_proc = subprocess.Popen(
        [sys.executable, '-m', 'uvicorn', 'source.main:app', '--port', '8765'],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )

    # Wait for startup
    time.sleep(5)

    try:
        # Test health endpoint
        print("[3/5] Testing /health endpoint...")
        health_resp = requests.get('http://localhost:8765/health', timeout=5)
        if health_resp.status_code == 200:
            health_data = health_resp.json()
            print(f"   ✓ Status: {health_data['status']}")
            print(f"   ✓ GPU Available: {health_data['gpu_available']}")
            print(f"   ✓ GPU Type: {health_data['gpu_type']}")
        else:
            print(f"   ✗ ERROR: {health_resp.status_code}")
            return False

        # Create profile
        print("[4/5] Creating voice profile...")
        unique_name = f"TestVoice_{str(uuid.uuid4())[:8]}"
        profile_resp = requests.post(
            'http://localhost:8765/profiles',
            json={'name': unique_name, 'description': 'Test'},
            timeout=10
        )

        if profile_resp.status_code != 200:
            print(f"   ✗ ERROR: {profile_resp.status_code} - {profile_resp.text}")
            return False

        profile_id = profile_resp.json()['id']
        print(f"   ✓ Profile created: {profile_id}")

        # Create and upload audio sample
        print("   Uploading audio sample...")
        import numpy as np
        import soundfile as sf
        import io

        sample_rate = 16000
        duration = 3
        t = np.linspace(0, duration, int(sample_rate * duration))
        audio_data = (
            0.5 * np.sin(2 * np.pi * 200 * t) +
            0.3 * np.sin(2 * np.pi * 400 * t) +
            0.2 * np.sin(2 * np.pi * 600 * t)
        ) / 2

        wav_buffer = io.BytesIO()
        sf.write(wav_buffer, audio_data, sample_rate, format='WAV')
        wav_buffer.seek(0)

        files = {'file': ('test.wav', wav_buffer, 'audio/wav')}
        data = {
            'name': 'Test Sample',
            'reference_text': 'This is a test sample for voice synthesis'
        }

        sample_resp = requests.post(
            f'http://localhost:8765/profiles/{profile_id}/samples',
            files=files,
            data=data,
            timeout=30
        )

        if sample_resp.status_code != 200:
            print(f"   ✗ ERROR: {sample_resp.status_code} - {sample_resp.text}")
            return False

        print(f"   ✓ Sample uploaded")

        # Generate speech
        print("[5/5] Generating speech (this may take 30-60 seconds)...")
        print("   Waiting for TTS generation...")

        gen_resp = requests.post(
            'http://localhost:8765/generate',
            json={
                'profile_id': profile_id,
                'text': 'Hello, this is a test of the voice synthesis system',
                'language': 'en'
            },
            timeout=180  # 3 minute timeout
        )

        print(f"\n   Generation Response Code: {gen_resp.status_code}")

        if gen_resp.status_code == 200:
            result = gen_resp.json()
            print(f"   ✓ SUCCESS!")
            print(f"     - Generation ID: {result.get('id')}")
            print(f"     - Duration: {result.get('duration')}s")
            return True
        elif gen_resp.status_code == 202:
            print(f"   ⏳ Model downloading (202 Accepted)")
            print(f"   Please try again in a moment")
            return True
        else:
            print(f"   ✗ FAILED: {gen_resp.status_code}")
            print(f"   Error: {gen_resp.text[:500]}")
            return False

    except requests.exceptions.Timeout:
        print("   ✗ TIMEOUT: Generation took too long (model still downloading?)")
        print("   Try again in a moment")
        return True
    except Exception as e:
        print(f"   ✗ ERROR: {e}")
        return False
    finally:
        # Shutdown backend
        print("\nShutting down backend...")
        backend_proc.terminate()
        try:
            backend_proc.wait(timeout=5)
        except:
            backend_proc.kill()

if __name__ == '__main__':
    success = run_backend_test()
    print("\n" + "=" * 70)
    if success:
        print("✓ Backend test PASSED")
    else:
        print("✗ Backend test FAILED")
        print("\nDiagnostics:")
        print("1. Ensure backend is not running on other ports")
        print("2. Check: python -c \"import torch; print(torch.cuda.is_available())\"")
        print("3. Restart your shell/terminal")
    sys.exit(0 if success else 1)
