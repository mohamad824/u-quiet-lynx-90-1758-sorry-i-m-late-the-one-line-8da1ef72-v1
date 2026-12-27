from pathlib import Path

line = "Sorry I'm late, my cat sat on my laptop and sent a half-finished apology to my boss, so now I'm late and somehow more sorry."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(line, encoding="utf-8")
