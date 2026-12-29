(() => {
  const input = el("input"); input.id = "search"; input.type = "search";
  input.placeholder = "Трек или исполнитель"; input.setAttribute("aria-label", "Поиск трека или исполнителя");
  app.before(input);
  const side = el("nav"); side.id = "side"; document.body.prepend(side);
  const norm = s => String(s).toLowerCase().replace(/ё/g, "е").trim();
  const link = (href, text, src) => {
    const a = el("a"); a.href = href;
    if (src) a.append(img(src));
    a.append(text);
    a.onclick = () => { input.value = ""; render(); };
    return a;
  };
  const original = render;
  render = () => {
    side.replaceChildren(link("#", "⌂ Главная"), link("upload.html", "＋ Выложить музыку"),
      ...artists.map(x => link("#" + encodeURIComponent(x.name), x.name, url("artists", x.name, "icon.png"))));
    const q = norm(input.value);
    if (!q) return original();
    app.replaceChildren();
    const found = artists.filter(a => norm(a.name).includes(q));
    const tracks = [...new Set(artists.flatMap(a => a.tracks))]
      .filter(t => norm(t.title + " " + t.authors.join(" ")).includes(q))
      .sort((x, y) => plays(y) - plays(x));
    if (found.length) {
      const grid = el("div", "grid");
      for (const a of found) grid.append(card("#" + encodeURIComponent(a.name), url("artists", a.name, "icon.png"), a.name, "Исполнитель", ""));
      app.append(el("h2", "", "Исполнители"), grid);
    }
    if (tracks.length) app.append(el("h2", "", "Треки"));
    for (const t of tracks) {
      const row = el("button", "track" + (current === t ? " on" : ""));
      const info = el("span", "info");
      info.append(el("b", "", t.title), el("small", "authors", t.authors.join(", ")));
      row.append(img(pic(t.cover) || url("artists", t.artist, "icon.png")), info, el("small", "count", "▶ " + plays(t)));
      row.onclick = () => { queue = tracks; play(t); };
      app.append(row);
    }
    if (!found.length && !tracks.length) app.append(el("p", "dim", "Ничего не найдено. Попробуй другое слово."));
  };
  input.oninput = () => render();
  window.onhashchange = () => { input.value = ""; render(); scrollTo(0, 0); };
})();
