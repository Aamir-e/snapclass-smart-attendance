import io
import json
import numpy as np
import librosa
import streamlit as st
from resemblyzer import VoiceEncoder, preprocess_wav


@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()


def _to_embedding_array(embedding):
    if embedding is None:
        return None
    if isinstance(embedding, str):
        embedding = json.loads(embedding)
    arr = np.asarray(embedding, dtype=np.float32)
    if arr.size == 0:
        return None
    norm = np.linalg.norm(arr)
    return arr / norm if norm > 0 else None


def get_voice_embedding(audio_bytes):
    try:
        encoder = load_voice_encoder()
        audio, _ = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio, source_sr=16000)
        emb = encoder.embed_utterance(wav)
        return _to_embedding_array(emb)
    except Exception as e:
        st.error(f"Voice recog error: {e}")
        return None


def identify_speaker(new_embedding, candidate_dict, threshold=0.65):
    new_emb = _to_embedding_array(new_embedding)
    if new_emb is None or not candidate_dict:
        return None, 0.0

    best_sid = None
    best_score = -1.0

    for sid, stored_embedding in candidate_dict.items():
        stored_emb = _to_embedding_array(stored_embedding)
        if stored_emb is None or stored_emb.shape != new_emb.shape:
            continue
        similarity = float(np.dot(new_emb, stored_emb))
        if similarity > best_score:
            best_score = similarity
            best_sid = sid

    if best_sid is not None and best_score >= threshold:
        return best_sid, best_score
    return None, 0.0


# Backward-compatible alias for existing callers
indentify_speaker = identify_speaker


def process_bulk_audio(audio_bytes, candidates_dict, threshold=0.65):
    try:
        encoder = load_voice_encoder()
        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segments = librosa.effects.split(audio, top_db=30)

        identified_results = {}
        for start, end in segments:
            if (end - start) < sr * 0.5:
                continue
            segment_audio = audio[start:end]
            wav = preprocess_wav(segment_audio, source_sr=sr)
            embedding = encoder.embed_utterance(wav)

            sid, score = identify_speaker(embedding, candidates_dict, threshold)
            if sid is not None:
                if sid not in identified_results or score > identified_results[sid]:
                    identified_results[sid] = score

        return identified_results

    except Exception as e:
        st.error(f"Bulk process error: {e}")
        return {}