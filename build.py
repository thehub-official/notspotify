# Собирает library.json из папки artists
import json, pathlib

library = []
root = pathlib.Path("artists")
for artist in sorted(p for p in root.glob("*") if p.is_dir()):
    tracks = []
    for folder in sorted(p for p in artist.iterdir() if p.is_dir()):
        meta, audio = folder / "track.json", folder / "audio.mp3"
        if not (meta.exists() and audio.exists()):
            print("Пропущен (нет track.json или audio.mp3):", folder)
            continue
        try:
            data = json.loads(meta.read_text(encoding="utf-8-sig"))
            tracks.append({
                "title": data.get("title") or folder.name,
                "duration": data.get("duration", ""),
                "plays": data.get("plays", 0),
                "year": data.get("year", ""),
                "artist": artist.name,
                "folder": folder.name,
                "path": folder.as_posix(),
            })
        except Exception as e:
            print("Ошибка в", meta, e)
    library.append({"name": artist.name, "tracks": tracks})

pathlib.Path("library.json").write_text(json.dumps(library, ensure_ascii=False), encoding="utf-8")
