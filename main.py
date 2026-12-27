from pathlib import Path

EXCUSE = "Sorry for the late reply; I've been drafting it in my head for days, and it turns out my head has no Send button."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(EXCUSE, encoding="utf-8")
