import os
import json
from srt_utils import read_srt, write_srt, split_srt_into_chunks
from openai_client import translate_text
from prompt_profiles import PROFILES, DEFAULT_PROFILE

ADDON_DATA_PATH = os.path.join(os.getcwd(), "data")
STATE_FILE = os.path.join(ADDON_DATA_PATH, "resume_state.json")

def ensure_data_dir():
    if not os.path.exists(ADDON_DATA_PATH):
        try:
            os.makedirs(ADDON_DATA_PATH)
        except:
            pass

def load_state():
    ensure_data_dir()
    if not os.path.exists(STATE_FILE):
        return {}
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def save_state(state):
    ensure_data_dir()
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)
    except:
        pass

def translate_files(api_key, folder, srt_files, progress_callback=None, profile_key=None, model_key=None, clean_sdh=False):
    state = load_state()
    p_key = profile_key or DEFAULT_PROFILE
    profile = PROFILES.get(p_key, PROFILES[DEFAULT_PROFILE])
    system_prompt = profile["prompt"]
    m_key = model_key or "gpt-4o-mini"

    translated_count = 0

    for file_index, filename in enumerate(srt_files, start=1):
        if filename.lower().endswith(".pl.srt"):
            continue

        input_path = os.path.join(folder, filename)
        output_name = filename.rsplit('.', 1)[0] + ".PL.srt"
        output_path = os.path.join(folder, output_name)

        if os.path.exists(output_path) and filename not in state:
            continue

        original_text = read_srt(input_path)
        if not original_text:
            continue

        chunks = split_srt_into_chunks(original_text, clean_sdh=clean_sdh)
        file_state = state.get(filename, {})
        last_chunk = file_state.get("last_chunk", 0)
        translated_chunks = file_state.get("translated_chunks", [])
        total_chunks = len(chunks)

        if total_chunks == 0:
            continue

        # --- TUTAJ DODAŁEM KOMUNIKAT O WZNAWIANIU ---
        is_resuming = last_chunk > 0

        for chunk_index in range(last_chunk, total_chunks):
            if progress_callback:
                # Jeśli wznawiamy, dodajemy info do tekstu postępu
                status_text = f"Wznawiam: {filename}" if is_resuming else filename
                progress_callback(file_index - 1 + (chunk_index / total_chunks), status_text)

            translated = translate_text(api_key, chunks[chunk_index], system_prompt, m_key)

            if translated:
                translated_chunks.append(translated)
                state[filename] = {
                    "last_chunk": chunk_index + 1,
                    "translated_chunks": translated_chunks
                }
                save_state(state)
            else:
                raise Exception(f"Błąd API w pliku {filename}")

        final_text = "\n\n".join(translated_chunks)
        write_srt(output_path, final_text)
        translated_count += 1

        if filename in state:
            del state[filename]
            save_state(state)

    return translated_count