import os
import sys
from config import load_env
from tg_bot import send_message
from reader import load_state, save_state, read_new_files

TEST_LOG = "/tmp/test.log"
STATE_PATH = ".state.json"

def test_tg():
    print("=== TEST TG ===")
    try:
        token, chat_id = load_env()
    except Exception as e:
        print("ENV FAIL:", e)
        return False

    ok = send_message(token, chat_id, "logscan: test message")
    print("TG SEND:", "OK" if ok else "FAIL")
    return ok

def test_reader():
    print("=== TEST READER ===")

    with open(TEST_LOG, "w", encoding="utf-8") as f:
        f.write("line1\n")
        f.write("line2\n")

    if os.path.exists(STATE_PATH):
        os.remove(STATE_PATH)

    state = load_state(STATE_PATH)
    print("INIT STATE:", state)

    lines, state = read_new_files(TEST_LOG, state)
    print("FIRST READ:", lines)
    print("STATE AFTER FIRST:", state)

    save_state(STATE_PATH, state)
    loaded = load_state(STATE_PATH)
    print("STATE RELOADED:", loaded)

    lines2, state2 = read_new_files(TEST_LOG, loaded)
    print("SECOND READ (expect []):", lines2)

    with open(TEST_LOG, "a", encoding="utf-8") as f:
        f.write("line3\n")
        f.write("partial without newline")

    lines3, state3 = read_new_files(TEST_LOG, state2)
    print("THIRD READ (expect line3 only):", lines3)
    print("STATE AFTER THIRD:", state3)

    with open(TEST_LOG, "a", encoding="utf-8") as f:
        f.write("\n")

    lines4, state4 = read_new_files(TEST_LOG, state3)
    print("FOURTH READ (expect completed partial):", lines4)

    ok = (
        lines == ["line1", "line2"]
        and lines2 == []
        and lines3 == ["line3"]
        and lines4 == ["partial without newline"]
    )
    print("READER:", "OK" if ok else "FAIL")
    return ok

def main():
    tg_ok = test_tg()
    rd_ok = test_reader()

    if tg_ok and rd_ok:
        print("ALL TESTS PASSED")
        return 0
    print("SOME TESTS FAILED")
    return 1

if __name__ == "__main__":
    sys.exit(main())