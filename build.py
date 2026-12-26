# Собирает library.json из папки artists
import json, pathlib

def read(file):
    return json.loads(file.read_text(encoding="utf-8-sig"))

def cover(folder):
    for name in ("cover", "icon"):
        for ext in ("png", "jpg", "jpeg", "webp"):
            file = folder / f"{name}.{ext}"
            if file.exists():
                return file.as_posix()
    return ""

def subfolders(folder):
    return sorted(p for p in folder.glob("*") if p.is_dir())

def track(folder, artist):
    meta, audio = folder / "track.json", folder / "audio.mp3"
    if not (meta.exists() and audio.exists()):
        print("Пропущен (нет track.json или audio.mp3):", folder)
        return None
    try:
        data = read(meta)
        return {
            "title": data.get("title") or folder.name,
            "duration": data.get("duration", ""),
            "plays": data.get("plays", 0),
            "year": data.get("year", ""),
            "number": data.get("number", 0),
            "artist": artist,
            "authors": data.get("authors", []),
            "path": folder.as_posix(),
            "cover": cover(folder),
        }
    except Exception as e:
        print("Ошибка в", meta, e)

library = []
for artist in subfolders(pathlib.Path("artists")):
    tracks, albums = [], []
    for folder in subfolders(artist):
        if not (folder / "album.json").exists():
            t = track(folder, artist.name)
            if t:
                tracks.append(t)
            continue
        try:
            data = read(folder / "album.json")
        except Exception as e:
            print("Ошибка в album.json:", folder, e)
            data = {}
        items = [t for t in (track(f, artist.name) for f in subfolders(folder)) if t]
        items.sort(key=lambda t: int(t["number"] or 0))
        album = {"id": folder.name, "title": data.get("title") or folder.name,
                 "year": data.get("year", ""), "cover": cover(folder)}
        for t in items:
            t["album"] = folder.name
            t["cover"] = t["cover"] or album["cover"]
            t["year"] = t["year"] or album["year"]
        albums.append(album)
        tracks += items
    library.append({"name": artist.name, "tracks": tracks, "albums": albums})

pathlib.Path("library.json").write_text(json.dumps(library, ensure_ascii=False), encoding="utf-8")
