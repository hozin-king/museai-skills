"""Quick local blocking from spoken text. No LLM, API, or hidden generation."""
import re

from storyboard import create, write, prepare


POSES = {
    "jump": {"lompat", "melompat", "meloncat", "loncat", "melompatlah", "jump", "jumps", "jumped", "jumping", "leap"},
    "wave": {"melambai", "melambaikan", "menyapa", "halo", "hai", "wave", "waves", "waved", "waving", "hello"},
    "shock": {"loh", "lho", "kok", "kaget", "terkejut", "ternyata", "mendadak", "shocked", "suddenly", "surprise"},
    "point": {"tunjuk", "menunjuk", "menunjukkan", "lihat", "menatap", "look", "looked", "points", "pointed", "point"},
    "walk": {"jalan", "berjalan", "berlari", "melangkah", "pergi", "walk", "walked", "walks", "walking", "run", "ran"},
}
PROPS = {"coin": {"koin", "coin", "coins"}, "box": {"kotak", "box", "boxes"}, "ball": {"bola", "ball", "balls"}}


def draft(script, directory, language="auto", wpm=None):
    text = script.read_text(encoding="utf-8-sig")
    tokens = [re.sub(r"[^\w]", "", word.casefold()) for word in text.split()]
    if language == "auto":
        clues = set(tokens)
        indonesian = {"di", "dan", "yang", "aku", "dia", "kamu", "kota", "ini", "tidak", "sebuah",
                      "dunia", "adalah", "lalu", "ada", "seorang", "koin", "melompat", "kotak", "bola"}
        english = {"the", "and", "this", "she", "in", "a", "town", "world", "i", "is", "his", "one"}
        language = "id" if len(clues & indonesian) > len(clues & english) else "en"
    speed = wpm if wpm is not None else (180 if language == "id" else 223)
    p = create(script, directory, speed, language, "local")
    p["cast"] = [dict(id="lead", color="#159B9D", description="Original teal-shirted stand-in.")]
    p["world_key"] = "Daylit plaza with colorful houses. Local timing rehearsal."
    for n, b in enumerate(p["blocks"]):
        role = "Pembuka" if not n else "Penutup" if n+1 == len(p["blocks"]) else "Perkembangan"
        b.update(character_ids=["lead"], role=role, scene="Stand-in facing the viewer in the plaza.")
    triggers = [s["trigger"] for s in p["shots"]] + [len(tokens)]
    moves = {"shock": "push", "point": "pull"}
    for i, shot in enumerate(p["shots"]):
        words = tokens[triggers[i]:triggers[i+1]]
        pose = next((k for w in words for k, group in POSES.items() if w in group), "idle")
        prop = next((k for w in words for k, group in PROPS.items() if w in group), "none")
        shot.update(pose=pose, prop=prop, move=moves.get(pose, "hold"), caption_y=.73,
                    action=f"Local pose {pose}, prop {prop}.")
    write(directory / "plan.json", p)
    write(directory / "notes.md", "# DRAF lokal\n\nSatu pemeran pengganti, aksi dari kata kunci, "
          "waktu perkiraan. Susun ulang arahan kreatif sebelum produksi.\n")
    return prepare(directory)
