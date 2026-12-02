import os

# Chosen text: the parrot premise wins K4 (no one else will use a parrot
# cancelling the alarm) while staying a deadpan, sayable excuse (K3) whose
# laugh lands in the words themselves (K2). One line, 100 characters.
TEXT = "My neighbour's parrot learned my alarm sound and has been cancelling it every morning since Tuesday."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
