import re

# Wyrażenie do wyłapywania bloków SRT
SRT_BLOCK_RE = re.compile(
    r"(\d+\s*\n\d{2}:\d{2}:\d{2},\d{3}\s*-->\s*\d{2}:\d{2}:\d{2},\d{3}\s*\n.*?)(?=\n\s*\n|\Z)",
    re.DOTALL
)

def clean_unwanted_content(text):
    """
    Bardziej rygorystyczne usuwanie piosenek, opisów SDH i imion postaci.
    """
    lines = text.split('\n')
    cleaned_lines = []
    
    # Symbole piosenek
    song_symbols = ['♪', '♫', '#', '∮']
    
    for line in lines:
        stripped_line = line.strip()
        
        # 1. Usuwamy linie z nutkami
        if any(symbol in stripped_line for symbol in song_symbols):
            continue
            
        # 2. Usuwamy całe linie, które są w nawiasach (np. [krzyczą])
        # oraz usuwamy nawiasy z wnętrza linii, jeśli coś poza nimi zostaje
        temp_line = re.sub(r'\[.*?\]', '', stripped_line)
        temp_line = re.sub(r'\(.*?\)', '', temp_line)
        
        # 3. Usuwamy imiona i tagi na początku linii (np. "Dowódca:", "Alexander:")
        # Szukamy słowa na początku, które kończy się dwukropkiem
        temp_line = re.sub(r'^[A-Za-z0-9żźćńółęąśŻŹĆŃÓŁĘĄŚ\s]+:\s*', '', temp_line)

        # Jeśli po tych wszystkich zabiegach coś zostało w linii, dodajemy ją
        if temp_line.strip():
            cleaned_lines.append(temp_line.strip())
            
    return '\n'.join(cleaned_lines)

def read_srt(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            content = f.read()
            return content.replace('\r\n', '\n').strip()
    except Exception:
        return ""

def write_srt(path, content):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
    except Exception:
        pass

def split_srt_into_chunks(srt_text, max_chars=5000, clean_sdh=False):
    if not srt_text:
        return []

    blocks = SRT_BLOCK_RE.findall(srt_text)
    chunks = []
    current_chunk_blocks = []
    current_length = 0

    for block in blocks:
        if clean_sdh:
            # Rozbijamy blok na: 1. Numer, 2. Czas, 3. Tekst
            parts = block.split('\n', 2)
            if len(parts) > 2:
                header = parts[0] + '\n' + parts[1]
                content = parts[2]
                
                cleaned_content = clean_unwanted_content(content)
                
                # Jeśli po wyczyszczeniu tekst zniknął (np. był tam tylko opis), 
                # pomijamy cały ten numerowany blok napisów
                if not cleaned_content.strip():
                    continue
                
                block_to_add = header + '\n' + cleaned_content
            else:
                block_to_add = block.strip()
        else:
            block_to_add = block.strip()

        if current_length + len(block_to_add) + 2 > max_chars and current_chunk_blocks:
            chunks.append("\n\n".join(current_chunk_blocks))
            current_chunk_blocks = [block_to_add]
            current_length = len(block_to_add)
        else:
            current_chunk_blocks.append(block_to_add)
            current_length += len(block_to_add) + 2

    if current_chunk_blocks:
        chunks.append("\n\n".join(current_chunk_blocks))

    return chunks