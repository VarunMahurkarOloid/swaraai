# 🎙️ SwaraAI — Make Your Computer Talk In Your Voice (or Any Voice You Want)

## What is SwaraAI? (Explained Simply)

Imagine you could teach your computer to talk in your voice, or any voice you want. That's what **SwaraAI** does!

Here's the idea:
1. **You record a few seconds of yourself talking** (or someone else)
2. **You give it some text** ("Hello, my name is John")
3. **SwaraAI reads that text back to you in the voice you recorded**

It's like a magic voice machine that learns to sound like you. Your computer listens to your voice, understands the unique way you talk (your accent, speed, emotions), and then uses that to read anything you want.

---

## How Does It Work? (The Simple Version)

Think of it like teaching a robot to draw:

1. **First, you show it examples** - You give SwaraAI a recording of your voice + the text you said
2. **It learns your voice pattern** - Like studying how you draw circles, lines, curves
3. **Then you can ask it to draw new things** - You ask SwaraAI to read new text, and it uses what it learned about your voice
4. **It creates the new drawing** - SwaraAI generates audio that sounds like you reading the new text

All of this happens **on your computer locally** (not on someone else's servers) and uses **GPU acceleration** (a special powerful chip) to make it super fast.

---

## Key Features

- 🎙️ **Voice Cloning** - Record yourself, SwaraAI learns your voice
- 📝 **Text-to-Speech** - Type anything, hear it in your voice
- 🎯 **Speech-to-Text** - Upload audio, get the text automatically (99%+ accuracy)
- 🤖 **AI Text Generator** - Generate creative text using AI, then read it in your voice
- 💾 **Memory** - Keeps track of everything you've created
- 🖼️ **Voice Profiles** - Organize different voices with pictures and descriptions
- ⚡ **Super Fast** - Uses special GPU hardware to be 10x faster than normal computers

---

## 🏗️ How It's Built (The Parts & What They Do)

### **The Three Main Pieces**

Imagine a restaurant:
- **Frontend** = The waiter (what you see and talk to)
- **Backend** = The kitchen (where the cooking happens)
- **Database** = The storage room (where we keep everything)

### **1. Frontend (The Waiter) - What You See**

This is the website you use. It's built with **React** (a popular tool for making websites).

**What you can do:**
- See a list of your voice profiles
- Record your voice
- Type text and hear it read back
- See all the audio you've created
- Upload audio to transcribe (listen → text)
- Generate creative text with AI

It's all visual, friendly, and easy to use.

### **2. Backend (The Kitchen) - Where the Magic Happens**

This is the brain of the operation. It runs on your computer and handles all the hard work.

**What it does:**
- **Listens to your requests** from the website
- **Loads AI models** (think: "teacher programs" that know how to talk)
- **Processes your voice recordings** to understand them
- **Generates new speech** based on your voice
- **Transcribes audio to text** (listens to sound → writes words)
- **Generates creative text** using AI
- **Saves everything** to the database

It uses **PyTorch** (a tool that makes AI work) and special **NVIDIA GPU** hardware to make everything super fast.

### **3. Database (The Storage Room) - Where Everything Gets Saved**

This is where we keep all your data:
- **Your voice profiles** (the names, descriptions, pictures)
- **Your voice recordings** (the audio files you trained the system with)
- **Generated audio** (everything you created)
- **History** (so you can find things later)
- **Settings and metadata** (extra info about everything)

It uses **SQLite**, which is like a simple filing system that's easy and fast.

---

## 📊 Project Architecture (The Technical Version)

### Overview Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     Frontend (React + TypeScript)                │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐            │
│  │ Profiles     │ │ Speech Gen   │ │ History      │            │
│  │ Page         │ │ Page         │ │ Page         │            │
│  └──────────────┘ └──────────────┘ └──────────────┘            │
│           ↓               ↓               ↓                     │
│  ┌──────────────────────────────────────────────────┐          │
│  │      React Hooks & Query Client (TanStack)       │          │
│  │  • useSynthesis()                                │          │
│  │  • useVoiceProfiles()                            │          │
│  │  • useAudioRecording()                           │          │
│  │  • useTranscription()                            │          │
│  └──────────────────────────────────────────────────┘          │
│           ↓                                                     │
│  ┌──────────────────────────────────────────────────┐          │
│  │              REST API Client (api.ts)             │          │
│  │  • Profiles (CRUD)                               │          │
│  │  • Generation (TTS)                              │          │
│  │  • History (Search/Filter)                       │          │
│  │  • Transcription (STT)                           │          │
│  │  • LLM Generation                                │          │
│  └──────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              ↓ HTTP/JSON
┌─────────────────────────────────────────────────────────────────┐
│                  Backend (FastAPI + SQLAlchemy)                  │
│  ┌──────────────────────────────────────────────────┐           │
│  │  API Endpoints (main.py)                         │           │
│  │  • /profiles/* (Voice Management)                │           │
│  │  • /generate (TTS Generation)                    │           │
│  │  • /transcribe (STT Transcription)               │           │
│  │  • /history/* (Generation History)               │           │
│  │  • /llm/* (LLM Generation)                       │           │
│  │  • /gpu/info (GPU Status)                        │           │
│  │  • /health (Server Health)                       │           │
│  └──────────────────────────────────────────────────┘           │
│           ↓                                                      │
│  ┌──────────────────────────────────────────────────┐           │
│  │     Backend Abstraction Layer (backends/)         │           │
│  │  • TTSBackend (Qwen3-TTS)                        │           │
│  │  • STTBackend (faster-whisper)                   │           │
│  │  • LLMBackend (Qwen3 Models)                     │           │
│  │  Both with GPU-only mode enforcement             │           │
│  └──────────────────────────────────────────────────┘           │
│           ↓                                                      │
│  ┌──────────────────────────────────────────────────┐           │
│  │   Database Layer (SQLAlchemy ORM)                │           │
│  │  • VoiceProfile                                  │           │
│  │  • ProfileSample                                 │           │
│  │  • Generation                                    │           │
│  │  • Story / StoryItem                             │           │
│  │  • AudioChannel / ChannelDeviceMapping           │           │
│  └──────────────────────────────────────────────────┘           │
│           ↓                                                      │
│  ┌──────────────────────────────────────────────────┐           │
│  │      SQLite Database (profiles.db)               │           │
│  │      Audio Files Storage                         │           │
│  │      HuggingFace Model Cache                     │           │
│  └──────────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎬 Simple Workflow Example - Your First Time Using SwaraAI

Let's say you want to create a voice profile for your friend John. Here's what happens:

### **Step 1: Create a Voice Profile**
- You open the website
- You click "New Voice Profile"
- You type: Name = "John's Voice", Language = "English"
- You click "Create"
- **What happens behind the scenes:** The website sends this to the backend, the backend saves it to the database, and you now have a profile ready for training

### **Step 2: Train It With Your Voice**
- You click "Record Sample"
- John speaks into the microphone: "Hello, my name is John. I like to play basketball."
- You click "Stop"
- You click "Generate Text" - SwaraAI automatically writes down: "Hello, my name is John. I like to play basketball."
- You click "Save Sample"
- **What happens behind the scenes:** The website sends the audio to the backend. The backend loads a special AI model that listens to John's voice and learns the patterns (how he sounds, his accent, his speed). This voice pattern is saved in the database.

### **Step 3: Use the Voice**
- You type in a text box: "I am excited to be here today"
- You click "Generate Speech"
- After a few seconds, you hear it: John's voice reading your text!
- **What happens behind the scenes:** The backend uses what it learned about John's voice (from step 2) and the text you gave it, then uses special AI models to create new audio that sounds like John. The audio is saved, and you can hear it.

### **Step 4: Keep Your History**
- You click the "History" tab
- You see everything you've ever created
- You can search for a specific one, download it, or delete it
- **What happens behind the scenes:** The database keeps track of every generation, so you can find what you made

---

## 🔄 Complete Workflow — Step by Step (Technical Version)

### **Phase 1: Voice Profile Creation**

```
User Action: Create a new voice profile
     ↓
Frontend: VoiceProfiles.tsx → useVoiceProfiles().createProfile()
     ↓
React Hook: hooks/useSynthesis.ts (useMutation)
     ├─ Wraps api.createProfile()
     ├─ On success: queryClient.invalidateQueries(['profiles'])
     ├─ On error: setError(message)
     ↓
API Client: lib/api.ts
     ├─ POST /profiles { name, description, language }
     ├─ Pydantic validation (models.VoiceProfileCreate)
     ├─ name: 1-100 chars, language: en/zh/ja/ko/de/fr/ru/pt/es/it
     ↓
Backend: main.py @app.post("/profiles")
     ├─ Receives: VoiceProfileCreate request
     ├─ Validates: All fields pass Pydantic checks
     ├─ Generate: UUID for new profile
     ├─ Database: Insert VoiceProfile record
     ├─ Timestamps: auto-created (created_at, updated_at)
     ├─ Return: VoiceProfileResponse { id, name, ... }
     ↓
SQLAlchemy ORM: database.py
     ├─ Table: profiles (id, name, description, language, avatar_path, created_at, updated_at)
     ├─ Auto-commit transaction
     ↓
SQLite Database: profiles.db
     └─ Profile stored with generated UUID
```

### **Phase 2: Voice Sample Upload & Voice Extraction**

```
User Action: Record/Upload audio sample for profile
     ↓
Frontend: SampleUpload.tsx
     ├─ Record: useAudioRecording() → WebRTC MediaRecorder → Blob
     ├─ Optional: useTranscription() → STT → Auto-fill reference text
     ├─ Manual edit: User refines reference text if needed
     ├─ Submit: api.addProfileSample(profileId, audioBlob, referenceText)
     ↓
API Client: lib/api.ts
     ├─ FormData { file: audioBlob, reference_text: string }
     ├─ POST /profiles/{profileId}/samples
     ├─ Content-Type: multipart/form-data
     ↓
Backend: main.py @app.post("/profiles/{profile_id}/samples")
     ├─ Receive: File + reference_text
     ├─ Validate: Pydantic ProfileSampleCreate
     ├─ Save: Audio file to /data/samples/{sample_id}.wav
     ├─ Load: Qwen3-TTS model (if not already loaded)
     ├─ Extract: voice_prompt = model.create_voice_clone_prompt()
     │  └─ Uses acoustic feature extraction from Qwen3-TTS
     ├─ Cache: Store voice_prompt in memory + disk for future use
     ├─ Database: Insert ProfileSample record
     │  └─ Fields: id, profile_id, audio_path, reference_text
     ├─ Return: ProfileSampleResponse
     ↓
TTS Backend: backends/pytorch_backend.py PyTorchTTSBackend
     ├─ GPU Check: torch.cuda.is_available()
     │  └─ If False: Raise RuntimeError("CUDA GPU required...")
     ├─ Device: "cuda" (GPU-only mode)
     ├─ Load: Qwen3-TTS-12Hz-1.7B model
     │  ├─ torch_dtype: bfloat16 (16-bit float precision on GPU)
     │  ├─ device_map: "cuda" (explicit GPU placement)
     ├─ Process: create_voice_clone_prompt()
     │  ├─ Input: ref_audio (file path), ref_text (string)
     │  ├─ Output: voice_prompt (dict with acoustic features)
     │  └─ Features: Speaker embeddings, prosody info, acoustic style
     ├─ Cache: Store voice_prompt for reuse
     ├─ Memory: Keep in VRAM for 5min or until model unloaded
     ↓
Database: profile_samples table
     ├─ audio_path: "/data/samples/{sample_id}.wav"
     ├─ reference_text: "This is the reference text I recorded"
     ├─ profile_id: FK → profiles.id
     └─ Return to Frontend: ProfileSampleResponse
```

### **Phase 3: Text-to-Speech Generation**

```
User Action: Generate speech from text + voice profile
     ↓
Frontend: SpeechGeneration.tsx
     ├─ Form Input:
     │  ├─ profile_id: Selected voice profile
     │  ├─ text: Text to synthesize (1-5000 chars)
     │  ├─ language: en/zh/ja/ko/de/fr/ru/pt/es/it (default: en)
     │  ├─ model_size: "1.7B" or "0.6B" (default: 1.7B)
     │  ├─ instruct?: Optional instruction for delivery style
     │  └─ seed?: Optional integer for reproducibility
     ├─ State: useSynthesis() hook
     │  ├─ setIsGenerating(true)
     │  ├─ setError(null)
     │  ├─ setGeneratedAudio(null)
     ├─ Call: api.generate(GenerationRequest)
     ↓
API Client: lib/api.ts
     ├─ POST /generate { profile_id, text, language, model_size, instruct, seed }
     ├─ Pydantic validation (GenerationRequest)
     │  ├─ text: 1-5000 chars
     │  ├─ language: regex pattern ^(en|zh|ja|ko|de|fr|ru|pt|es|it)$
     │  └─ model_size: pattern ^(1\.7B|0\.6B)$
     ↓
Backend: main.py @app.post("/generate")
     ├─ Receive: GenerationRequest { profile_id, text, ... }
     ├─ Retrieve: VoiceProfile from DB by profile_id
     ├─ Retrieve: All ProfileSamples for this profile
     ├─ Load: Cached voice_prompt (from first sample)
     │  └─ If not cached: Extract on-demand using create_voice_clone_prompt()
     ├─ Call: tts.get_tts_model().generate()
     │  ├─ text: Prompt text (may be preprocessed for language)
     │  ├─ voice_prompt: Cached acoustic features
     │  ├─ instruct: Optional instruction for delivery
     │  ├─ seed: Optional for deterministic output
     │  ├─ language: Language code
     ├─ Save: Generated audio to /data/audio/{generation_id}.wav
     ├─ Calculate: duration = len(audio) / sample_rate
     ├─ Database: Insert Generation record
     ├─ Return: GenerationResponse { id, audio_path, duration, ... }
     ↓
TTS Backend: backends/pytorch_backend.py PyTorchTTSBackend
     ├─ GPU Check: torch.cuda.is_available()
     │  └─ If False: Raise RuntimeError("CUDA GPU required...")
     ├─ Device: "cuda"
     ├─ Load model (if not already loaded):
     │  ├─ Model size: Qwen3-TTS-12Hz-1.7B-Base or 0.6B-Base
     │  ├─ torch_dtype: bfloat16
     │  ├─ device_map: "cuda"
     ├─ Process: generate_voice_clone()
     │  ├─ Input:
     │  │  ├─ text: Text to synthesize
     │  │  ├─ voice_clone_prompt: Cached acoustic features
     │  │  ├─ instruct?: Delivery style instruction
     │  │  ├─ language: Language code
     │  │  └─ seed?: Random seed for reproducibility
     │  ├─ Processing:
     │  │  ├─ Tokenize text (language-aware)
     │  │  ├─ Generate acoustic features with voice cloning
     │  │  ├─ Optional: Apply instruction to adjust delivery
     │  │  ├─ Synthesize audio waveform
     │  │  └─ Optional: Apply seed for deterministic output
     │  ├─ Output: audio_array (numpy), sample_rate (24kHz)
     │  └─ Duration: len(audio_array) / sample_rate
     ├─ Return: (audio_array, sample_rate)
     ↓
Database: generations table
     ├─ Insert Generation record:
     │  ├─ id: UUID
     │  ├─ profile_id: FK → profiles.id
     │  ├─ text: Original prompt
     │  ├─ language: Language code
     │  ├─ audio_path: "/data/audio/{id}.wav"
     │  ├─ duration: Calculated duration
     │  ├─ seed: If provided
     │  ├─ instruct: If provided
     │  └─ created_at: Timestamp
     ↓
Frontend: SpeechGeneration.tsx
     ├─ Success:
     │  ├─ setIsGenerating(false)
     │  ├─ setGeneratedAudio(api.getAudioUrl(result.id))
     │  ├─ setLastGeneration(result)
     │  ├─ queryClient.invalidateQueries(['history']) [Update history]
     ├─ Display: AudioPlayer component
     │  ├─ Play/Pause button
     │  ├─ Progress bar
     │  ├─ Duration timer
     │  └─ Download button
     ├─ Error: Display error message to user
     └─ Finally: setIsGenerating(false)
```

### **Phase 4: Speech-to-Text Transcription**

```
User Action: Transcribe audio to text
     ↓
Frontend: SampleUpload.tsx
     ├─ Recording: WebRTC MediaRecorder → audioBlob
     ├─ Button Click: "Auto-transcribe"
     ├─ useTranscription().transcribe(audioBlob)
     ├─ State: isTranscribing = true
     ↓
React Hook: hooks/useTranscription.ts
     ├─ Call: api.transcribeAudio(audio, language?)
     ├─ FormData { file: audio, language?: string }
     ├─ POST /transcribe
     ↓
API Client: lib/api.ts
     ├─ FormData { file: audioBlob, language?: string }
     ├─ POST /transcribe
     ├─ No explicit validation (form upload)
     ↓
Backend: main.py @app.post("/transcribe")
     ├─ Receive: File upload + optional language hint
     ├─ Save: Temporary audio file
     ├─ Call: transcribe.get_whisper_model().transcribe()
     │  ├─ audio_path: Path to temp file
     │  ├─ language: Optional language code
     ├─ Delete: Temporary file after transcription
     ├─ Return: TranscriptionResponse { text, duration }
     ↓
STT Backend: backends/pytorch_backend.py PyTorchSTTBackend
     ├─ GPU Check: torch.cuda.is_available()
     │  └─ If False: Raise RuntimeError("CUDA GPU required...")
     ├─ Device: "cuda"
     ├─ Compute type: "float16" (mixed precision for CUDA)
     │  └─ GPU-only mode: Disabled int8 CPU fallback
     ├─ Load model (if not already loaded):
     │  ├─ Model: faster-whisper
     │  ├─ Size: medium or large (accuracy focus)
     │  ├─ device: "cuda"
     │  ├─ compute_type: "float16"
     │  └─ num_workers: 4 (parallel processing)
     ├─ Preprocessing:
     │  ├─ Load audio from file
     │  ├─ Resample to 16kHz (if needed)
     │  ├─ Normalize amplitude
     │  ├─ Remove silence
     │  ├─ Noise reduction (noisereduce library)
     ├─ Process: model.transcribe()
     │  ├─ Input: Preprocessed audio array
     │  ├─ Options:
     │  │  ├─ language: whisper_language (if provided)
     │  │  ├─ task: "transcribe" (not translate)
     │  │  ├─ beam_size: 5 (beam search for accuracy)
     │  │  ├─ temperature: 0.0 (deterministic)
     │  │  ├─ condition_on_previous_text: false (avoid error accumulation)
     │  │  ├─ compression_ratio_threshold: 2.4 (skip noisy segments)
     │  │  └─ no_speech_threshold: 0.6
     │  ├─ Output: segments = [(text, confidence), ...]
     ├─ Post-processing:
     │  ├─ Join segments: " ".join([seg.text for seg in segments])
     │  ├─ Fix punctuation
     │  ├─ Capitalize first letter
     │  ├─ Fix common transcription errors
     ├─ Calculate: duration = audio_length / sample_rate
     ├─ Return: (text, duration)
     ↓
Frontend: SampleUpload.tsx
     ├─ Success:
     │  ├─ setReferenceText(text)
     │  ├─ isTranscribing = false
     │  ├─ Display: "Recording ready"
     ├─ Error: Show toast/alert to user
     └─ User: Manual edit & refinement of reference text
```

### **Phase 5: LLM Text Generation**

```
User Action: Generate text using Qwen3 LLM
     ↓
Frontend: (Future LLM page)
     ├─ Form Input:
     │  ├─ prompt: User prompt (required)
     │  ├─ system_prompt?: System instruction
     │  ├─ max_tokens?: Max output length (default: 512)
     │  └─ temperature?: Sampling temperature (default: 0.7)
     ├─ Call: api.llmGenerate(prompt, options)
     ↓
API Client: lib/api.ts
     ├─ POST /llm/generate { prompt, system_prompt, max_tokens, temperature }
     ├─ Pydantic validation (LLMGenerateRequest)
     │  └─ prompt: min_length=1 (required)
     ↓
Backend: main.py @app.post("/llm/generate")
     ├─ Receive: LLMGenerateRequest
     ├─ Call: llm.get_llm_model().generate()
     │  ├─ prompt: User text prompt
     │  ├─ system_prompt: Optional system instruction
     │  ├─ max_new_tokens: Max output tokens
     │  ├─ temperature: Sampling temperature
     ├─ Return: { text, tokens_generated }
     ↓
LLM Backend: backends/pytorch_backend.py PyTorchLLMBackend
     ├─ GPU Check: torch.cuda.is_available()
     │  └─ If False: Raise RuntimeError("CUDA GPU required for LLM inference")
     ├─ Device: "cuda" (GPU-only)
     ├─ Model Catalog:
     │  ├─ qwen3-0.6b: Qwen/Qwen3-0.6B-Instruct (~1.2GB VRAM)
     │  ├─ qwen3-1.7b: Qwen/Qwen3-1.7B-Instruct (~3.4GB VRAM) [DEFAULT]
     │  ├─ qwen3-4b: Qwen/Qwen3-4B-Instruct (~8GB VRAM)
     │  ├─ qwen3-8b: Qwen/Qwen3-8B-Instruct (~16GB VRAM)
     │  └─ qwen3-14b: Qwen/Qwen3-14B-Instruct (~28GB VRAM)
     ├─ Load (if not already loaded):
     │  ├─ Model ID: From MODEL_CATALOG[model_key]
     │  ├─ torch_dtype: torch.bfloat16
     │  ├─ device_map: "cuda"
     │  ├─ Tokenizer: AutoTokenizer.from_pretrained(model_id)
     ├─ Process: generate()
     │  ├─ Build chat template:
     │  │  ├─ If system_prompt: Add system message
     │  │  ├─ Add user message (prompt)
     │  │  ├─ Apply chat template (chat format specific to model)
     │  ├─ Tokenize: tokenizer(text, return_tensors="pt")
     │  ├─ Generate: model.generate()
     │  │  ├─ max_new_tokens: Limit output length
     │  │  ├─ temperature: Control randomness (0=deterministic, 1+=random)
     │  │  ├─ do_sample: true (use sampling, not greedy)
     │  │  ├─ Device: GPU tensors (no CPU transfer)
     │  ├─ Extract: New tokens only (remove prompt tokens)
     │  ├─ Decode: tokenizer.decode(new_tokens, skip_special_tokens=true)
     ├─ Return: (text, tokens_generated)
     ↓
Frontend: (Future page)
     ├─ Display: Generated text in editable textarea
     ├─ Copy: Button to copy to clipboard
     ├─ Regenerate: Button to generate again with different settings
     └─ Use: Integrate with TTS for voice output
```

### **Phase 6: Generation History**

```
User Action: Browse generation history
     ↓
Frontend: History.tsx
     ├─ Filters:
     │  ├─ search: Text search (updates on input)
     │  ├─ profileFilter: Profile filter dropdown
     │  ├─ limit: 20 items per page (hardcoded)
     │  ├─ offset: Pagination offset (0, 20, 40, ...)
     ├─ useQuery(['history', { search, profileFilter, offset, limit }])
     ├─ TanStack Query:
     │  ├─ queryKey: Changes when filters change
     │  ├─ placeholderData: Show old data while loading new
     │  ├─ Caching: Default 5 min stale time
     ├─ Call: api.getHistory(params)
     ↓
API Client: lib/api.ts
     ├─ Build query string:
     │  ├─ profile_id: profileFilter (if set)
     │  ├─ search: search query (if set)
     │  ├─ limit: 20
     │  ├─ offset: offset value
     ├─ GET /history?profile_id=...&search=...&limit=20&offset=0
     ↓
Backend: main.py @app.get("/history")
     ├─ Receive: HistoryQuery { profile_id?, search?, limit, offset }
     ├─ Validate: limit (1-100), offset (≥0)
     ├─ Build SQL query:
     │  ├─ SELECT: generations.*, profiles.name (as profile_name)
     │  ├─ JOIN: profiles ON generations.profile_id = profiles.id
     │  ├─ WHERE:
     │  │  ├─ If profile_id: generations.profile_id = ?
     │  │  ├─ If search: generations.text LIKE '%{search}%'
     │  ├─ ORDER BY: created_at DESC
     │  ├─ LIMIT: limit (20)
     │  ├─ OFFSET: offset value
     ├─ Execute: Query on SQLite
     ├─ Count: SELECT COUNT(*) for total
     ├─ Return: HistoryListResponse { items: [], total: int }
     ↓
Database: SQL Query
     ├─ generations table:
     │  ├─ Columns: id, profile_id, text, language, audio_path, duration, seed, instruct, created_at
     │  ├─ Index: (created_at) for fast sorting
     │  └─ Index: (profile_id) for fast filtering
     ├─ Full-text search: LIKE '%search_term%'
     │  └─ Note: Not indexed in current setup (consider FTS5 for performance)
     ├─ Pagination: LIMIT 20 OFFSET X
     ↓
Frontend: History.tsx
     ├─ Render: List of HistoryItem
     │  ├─ For each item:
     │  │  ├─ AudioPlayer (plays /audio/{id}.wav)
     │  │  ├─ Text preview (line-clamp-2)
     │  │  ├─ Metadata: profile, language, duration, timestamp
     │  │  ├─ Delete button: DELETE /history/{id}
     │  ├─ Pagination controls:
     │  │  ├─ Previous button: Disable if offset=0
     │  │  ├─ Page indicator: "{offset+1}–{min(offset+limit, total)} of {total}"
     │  │  ├─ Next button: Disable if offset+limit ≥ total
     ├─ Click: "Previous" → setOffset(offset - limit)
     └─ Click: "Next" → setOffset(offset + limit)
        └─ Query re-triggers with new offset
```

---

## 🔌 Complete API Reference

### **Health & System Endpoints**

```
GET /health
├─ Response: HealthResponse {
│    status: "healthy",
│    model_loaded: bool,
│    model_downloaded: bool | null,
│    model_size: string | null,
│    gpu_available: bool,
│    gpu_type: string | null,
│    vram_used_mb: float | null,
│    backend_type: string | null
│  }
├─ Polling: Every 15 seconds from frontend
├─ Purpose: Server status check, display in UI header
└─ Example response: {
     "status": "healthy",
     "model_loaded": true,
     "model_size": "1.7B",
     "gpu_available": true,
     "gpu_type": "CUDA (NVIDIA GeForce RTX 3070)",
     "vram_used_mb": 4521.5,
     "backend_type": "pytorch"
   }

GET /gpu/info
├─ Response: {
│    "available": bool,
│    "device_name": string | null,
│    "vram_total_mb": float | null,
│    "vram_used_mb": float | null,
│    "cuda_version": string | null,
│    "compute_capability": string | null
│  }
├─ Purpose: Detailed GPU diagnostics
└─ Example: {
     "available": true,
     "device_name": "NVIDIA GeForce RTX 3070",
     "vram_total_mb": 8192.0,
     "vram_used_mb": 4521.5,
     "cuda_version": "12.5",
     "compute_capability": "8.6"
   }

GET /
├─ Response: { message: "SwaraAI API", version: "0.1.0" }
└─ Purpose: Root endpoint, API version
```

### **Voice Profile Endpoints**

```
POST /profiles
├─ Request: VoiceProfileCreate {
│    name: string (1-100),
│    description?: string (0-500),
│    language: string (en|zh|ja|ko|de|fr|ru|pt|es|it, default: "en")
│  }
├─ Response: VoiceProfileResponse {
│    id: string,
│    name: string,
│    description: string | null,
│    language: string,
│    avatar_path: string | null,
│    created_at: datetime,
│    updated_at: datetime
│  }
├─ Error: 422 Unprocessable Entity (validation error)
└─ Database: Insert into profiles table

GET /profiles
├─ Response: List[VoiceProfileResponse]
├─ Caching: TanStack Query (stale: 5m, gc: 10m)
└─ Purpose: List all voice profiles

GET /profiles/{profile_id}
├─ Response: VoiceProfileResponse
├─ Error: 404 Not Found
└─ Purpose: Fetch single profile

DELETE /profiles/{profile_id}
├─ Response: { message: "deleted" }
├─ Cascade: Deletes associated samples, generations, mappings
└─ Purpose: Remove profile and all related data

POST /profiles/{profile_id}/samples
├─ Request: FormData { file: Blob, reference_text: string }
├─ Response: ProfileSampleResponse {
│    id: string,
│    profile_id: string,
│    audio_path: string,
│    reference_text: string
│  }
├─ Process:
│  ├─ Save audio file
│  ├─ Extract voice prompt (load TTS if needed)
│  ├─ Cache voice prompt for future generations
│  └─ Insert into profile_samples table
├─ GPU: CUDA required (RuntimeError if no GPU)
└─ Purpose: Add training sample to profile

GET /profiles/{profile_id}/samples
├─ Response: List[ProfileSampleResponse]
└─ Purpose: Fetch all samples for a profile

DELETE /profiles/samples/{sample_id}
├─ Response: { message: "deleted" }
└─ Purpose: Remove a single sample

POST /profiles/{profile_id}/avatar
├─ Request: FormData { avatar: File }
├─ Response: VoiceProfileResponse
└─ Purpose: Upload profile avatar image

DELETE /profiles/{profile_id}/avatar
├─ Response: VoiceProfileResponse
└─ Purpose: Remove avatar image
```

### **Speech Generation Endpoints**

```
POST /generate
├─ Request: GenerationRequest {
│    profile_id: string,
│    text: string (1-5000 chars),
│    language?: string (default: "en"),
│    seed?: integer,
│    model_size?: "1.7B" | "0.6B" (default: "1.7B"),
│    instruct?: string (optional delivery instruction)
│  }
├─ Response: GenerationResponse {
│    id: string,
│    profile_id: string,
│    text: string,
│    language: string,
│    audio_path: string,
│    duration: float (seconds),
│    seed: integer | null,
│    instruct: string | null,
│    created_at: datetime
│  }
├─ GPU: CUDA required (RuntimeError if no GPU)
├─ Latency: 2-10 seconds (depending on text length)
└─ Purpose: Core feature—generate speech from text using voice profile

GET /audio/{generation_id}
├─ Response: Binary WAV file (Content-Type: audio/wav)
├─ Purpose: Stream/download generated audio
└─ Used by: AudioPlayer, download buttons
```

### **Speech-to-Text Endpoints**

```
POST /transcribe
├─ Request: FormData { file: Blob, language?: string }
├─ Response: TranscriptionResponse {
│    text: string,
│    duration: float
│  }
├─ GPU: CUDA required (RuntimeError if no GPU)
├─ Accuracy: 99%+ with medium/large models
├─ Latency: 2-5 seconds
└─ Purpose: Auto-transcribe audio for reference text
```

### **Generation History Endpoints**

```
GET /history
├─ Query params:
│  ├─ profile_id?: string
│  ├─ search?: string
│  ├─ limit: int (1-100, default: 50)
│  ├─ offset: int (default: 0)
├─ Response: HistoryListResponse {
│    items: List[HistoryItem],
│    total: int
│  }
├─ Processing:
│  ├─ Filter by profile_id (if provided)
│  ├─ Full-text search on text field
│  ├─ Join with profiles for profile_name
│  ├─ Sort by created_at DESC
│  └─ Paginate using LIMIT/OFFSET
├─ Caching: TanStack Query with placeholderData for smooth pagination
└─ Purpose: Browse all generated audio with filters/pagination

DELETE /history/{generation_id}
├─ Response: { message: "deleted" }
├─ Process: Delete from DB + delete audio file
└─ Purpose: Remove generation from history
```

### **LLM Text Generation Endpoints** (NEW)

```
POST /llm/generate
├─ Request: LLMGenerateRequest {
│    prompt: string (required),
│    system_prompt?: string,
│    max_tokens?: number (default: 512),
│    temperature?: number (default: 0.7)
│  }
├─ Response: {
│    text: string,
│    tokens_generated: number
│  }
├─ GPU: CUDA required (RuntimeError)
├─ Models: qwen3-0.6b, 1.7b, 4b, 8b, 14b
├─ Latency: 1-30 seconds (depending on model size)
└─ Purpose: Generate text using local LLM

GET /llm/status
├─ Response: {
│    loaded: bool,
│    model_key: string,
│    device: string
│  }
└─ Purpose: Check if LLM is loaded in memory

GET /llm/models
├─ Response: {
│    models: [{ key: string, huggingface_id: string }, ...],
│    default: string
│  }
└─ Purpose: List available LLM models
```

---

## 📦 Database Schema

### **Core Tables**

| Table | Purpose | Key Fields |
|-------|---------|-----------|
| **profiles** | Voice profiles | id (UUID), name, description, language, avatar_path, created_at, updated_at |
| **profile_samples** | Training audio clips | id, profile_id (FK), audio_path, reference_text |
| **generations** | Generated audio history | id, profile_id (FK), text, language, audio_path, duration, seed, instruct, created_at |
| **stories** | Multi-voice compositions | id, name, description, created_at, updated_at |
| **story_items** | Items in stories | id, story_id (FK), generation_id (FK), start_time_ms, track, trim_start_ms, trim_end_ms |
| **audio_channels** | Output channels | id, name, is_default, created_at |
| **channel_device_mappings** | Channel↔Device mapping | id, channel_id (FK), device_id |
| **profile_channel_mappings** | Profile↔Channel mapping (M:M) | profile_id (FK), channel_id (FK) |

### **Relationships**

```
profiles (1) ──→ (N) profile_samples
   ↓
profiles (1) ──→ (N) generations
   ↓
generations (1) ──→ (N) story_items ←── (1) stories

profiles (M) ←──────────→ (M) audio_channels
            profile_channel_mappings

audio_channels (1) ──→ (N) channel_device_mappings
```

---

## 🚀 How To Get It Running (Installation Guide)

### **What You Need First**

Before you start, make sure you have:

1. **Python 3.10+** - Download from python.org
2. **Node.js** - Download from nodejs.org (this includes npm)
3. **NVIDIA GPU** - NVIDIA RTX 3070 or better (with 8GB of memory)
4. **NVIDIA Drivers** - The latest drivers for your graphics card
5. **CUDA 12.1+** - Special software that lets Python talk to your GPU

### **Check If Everything Works**

Before starting, open a terminal and run:
```bash
python --version          # Should show Python 3.10 or higher
node --version            # Should show a version number
npm --version             # Should show a version number
```

### **Step 1: Install the Backend (The Brain)**

The backend is what does all the hard work.

```bash
# Go to the backend folder
cd codebase/backend/source

# Install all the tools it needs (this might take 5-10 minutes)
pip install -r requirements.txt

# Start the backend server
python -m uvicorn main:app --reload --port 17493
```

You should see something like:
```
INFO:     Uvicorn running on http://127.0.0.1:17493
```

**Leave this running!** Don't close this window while you're using SwaraAI.

### **Step 2: Install the Frontend (The Waiter)**

Open a **NEW terminal window** and run:

```bash
# Go to the frontend folder
cd codebase/frontend/source

# Install all the website tools (this might take 3-5 minutes)
npm install

# Start the website
npm run dev
```

You should see:
```
  ➜  Local:   http://localhost:5173/
```

### **Step 3: Open It In Your Browser**

Open your web browser (Chrome, Firefox, Edge, Safari) and go to:
```
http://localhost:5173/
```

You should see the SwaraAI website! You're ready to go.

### **Troubleshooting**

**Problem:** "CUDA GPU required but not available"
- **Fix:** Make sure NVIDIA drivers are installed and up to date
- Check: Open a terminal and type `nvidia-smi` (you should see your GPU)

**Problem:** "SoX is not installed"
- **Fix:** Download SoX from http://sox.sourceforge.net/ and install it
- On Windows: Add the installation path to your system PATH environment variable

**Problem:** Website won't load
- **Fix:** Make sure the backend is still running (the first terminal window)
- Check: Go to http://127.0.0.1:17493/health - you should see "healthy"

---

## 💻 What's This About GPU? Why Do I Need It?

### **What's a GPU?**

Your computer has two types of chips:
- **CPU** (like a smart student) - Good at thinking step by step, one thing at a time
- **GPU** (like a whole class working together) - Good at doing thousands of simple things at the same time

AI models are kind of like showing millions of pictures to a student. A CPU would be slow (one picture at a time), but a GPU can handle many pictures at once. That's why AI needs a GPU to be fast.

### **Why NVIDIA Specifically?**

There are different types of GPUs (NVIDIA, AMD, Intel), but SwaraAI uses **NVIDIA** because:
- It has the best software tools for AI (called CUDA)
- It's the most common for AI work
- Most AI models are made for NVIDIA

### **What GPU Do I Need?**

- **Minimum**: NVIDIA RTX 3070 (has 8GB of memory)
- **Better**: RTX 4070 or better (faster)
- **Best**: RTX 4090 or A100 (professional grade)

If you have an older NVIDIA GPU (like GTX 1060), it might still work but could be slow.

### **How To Check Your GPU**

Open a terminal and type:
```bash
nvidia-smi
```

You should see something like:
```
NVIDIA GeForce RTX 3070   (this is your GPU name)
8192 MiB                  (this is how much memory it has)
```

### **Important Notes**

- **SwaraAI will NOT work without a GPU** - It will refuse to run to prevent crashes
- **First use is slower** - The AI models need to download (1-2 minutes), but it's only once
- **Models auto-clean up** - If you don't use it for 5 minutes, the AI models are removed from GPU memory so your GPU is free for other things

---

---

## 🔐 Security & Privacy

### **Your Data Is Safe (It Stays On Your Computer)**

- **Everything is local** - Your voice recordings, generated audio, and voice profiles are ONLY on your computer
- **No cloud** - Nothing is sent to the internet or to a company's servers
- **No tracking** - We don't know who you are or what you're doing
- **No ads** - No companies try to sell you things

### **Fair Warning**

- **For personal use only** - This is designed for you to use on your own computer
- **If you share it publicly** - You should add security (passwords, etc.)
- **Legal stuff** - Make sure you have permission to use any voice you clone

---

## 🎯 What Powers This? (Technology Explained Simply)

### **Frontend (Website Part)**
- **React** - Makes the website interactive and fast
- **TypeScript** - Makes the code safer and easier to fix bugs
- **Vite** - Makes the website load super quick
- **TailwindCSS** - Makes it look pretty

### **Backend (Brain Part)**
- **FastAPI** - The system that listens to requests from the website
- **PyTorch** - The AI tool that powers everything
- **Qwen3-TTS** - The AI model that creates speech
- **faster-whisper** - The AI model that converts speech to text
- **SQLAlchemy** - The tool that talks to the database

### **Database (Storage Part)**
- **SQLite** - A simple, fast database that's perfect for local use

### **GPU**
- **NVIDIA CUDA 12.5** - Special software that lets the AI run super fast on your graphics card

---

## ❓ FAQ - Questions People Usually Ask

### **Q: Do I need the internet?**
**A:** You need the internet to download the models the first time, but after that, everything works offline. You can use SwaraAI without internet!

### **Q: How long does it take to create a voice profile?**
**A:** Usually 1-2 minutes:
- Recording samples: 1 minute
- System learning your voice: 30 seconds
- Ready to use!

### **Q: How long does it take to generate speech?**
**A:** Usually 2-10 seconds depending on how much text you give it.

### **Q: Can I use other people's voices?**
**A:** Yes, but only with their permission! Just record them talking, and teach SwaraAI their voice.

### **Q: Does it work in other languages?**
**A:** Yes! Currently supports: English, Chinese, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian

### **Q: What if I don't have a GPU?**
**A:** It won't work. You absolutely need an NVIDIA GPU. You can't use your CPU instead.

### **Q: Can I make the voices sound like specific people (celebrities)?**
**A:** Yes technically, but it might be illegal or unethical. Make sure you have permission!

### **Q: Is the voice quality good?**
**A:** Yes, it's very natural! It's not a robotic voice like old text-to-speech. It sounds like a real person.

### **Q: Can I sell the audio I create?**
**A:** It depends on the voice. If it's your own voice, probably yes. If it's someone else's voice, you need their permission.

### **Q: What if something breaks?**
**A:** Check these things first:
1. Is the backend still running? (Check the terminal window)
2. Do you have a GPU? (Run `nvidia-smi`)
3. Are NVIDIA drivers up to date? (Check NVIDIA website)
4. Check the error message in the backend terminal window (scroll up to see what went wrong)

---

## 📞 Need Help?

- **Backend not starting?** Look for red text in the terminal window - it tells you what's wrong
- **Website not loading?** Make sure the backend is running
- **GPU issues?** Check your NVIDIA drivers are up to date
- **Audio quality bad?** Try recording a clearer sample voice

Good luck! 🎉
