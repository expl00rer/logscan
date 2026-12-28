import os
import json

def load_state(state_path):
    if not os.path.exists(state_path):
        return {"inode": None, "offset": 0}

    try:
        with open(state_path, "r", encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {"inode": None, "offset": 0}

    if not isinstance(state, dict) or "inode" not in state or "offset" not in state:
        return {"inode": None, "offset": 0}

    return state

def save_state(state_path, state):
    tmp_path = state_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp_path, state_path)

def read_new_files(log_path, state):
    st = os.stat(log_path)

    inode = st.st_ino
    offset = state["offset"]
    if state["inode"] != inode or st.st_size < offset:
        offset = 0

    lines = []
    with open(log_path, "rb") as f:
        f.seek(offset)
        while True:
            raw = f.readline()
            if raw == b"":
                break
            if not raw.endswith(b"\n"):
                break
            line = raw.decode("utf-8", errors="replace").rstrip("\r\n")
            lines.append(line)
            offset += len(raw)

    new_state = {"inode": inode, "offset": offset}
    return lines, new_state