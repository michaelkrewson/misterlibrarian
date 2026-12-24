// Checks reader-notes.js in a real (headless) Chrome on this folder's own pages: verse notes and highlights, the one notebook the English
// and Spanish editions share, the old per-edition notes joining it, sharing, and (AR-1627) keeping it all in a Micwyn account.
// Nothing leaves the machine: every page and file is served from here, and Micwyn's part is its own code, run on a throwaway database.
//   node tools/check_reader_notes.mjs            all of it, under a minute
// Playwright and Micwyn's code come from the Micwyn repo (MICWYN_REPO=<folder>, default ../agorai).
import fs from "node:fs"; import path from "node:path"; import assert from "node:assert/strict"; import { createRequire } from "node:module"; import { createHash } from "node:crypto";
const ROOT = path.resolve(import.meta.dirname, ".."), FROM = process.env.MICWYN_REPO || path.resolve(ROOT, "../agorai");
const { chromium } = createRequire(path.join(FROM, "package.json"))("playwright");
const SITE = "https://mistertranslation.com", KEY = "ml-annotations-v1", K16 = "/john-3.html#v3-16";
const MIME = { html: "text/html; charset=utf-8", js: "text/javascript", css: "text/css", png: "image/png", svg: "image/svg+xml", json: "application/json" };
const sha = (s) => createHash("sha256").update(s).digest("hex");

const browser = await chromium.launch();
// A reader's browser. store: what it already holds; micwyn: a play account ({ rows, tokens, codes, down, calls }), or none.
async function reader({ store = {}, micwyn = null, phone = false } = {}) {
  const ctx = await browser.newContext({ ...(phone ? { viewport: { width: 390, height: 800 }, isMobile: true, hasTouch: true } : { viewport: { width: 1100, height: 850 } }), serviceWorkers: "block" }), out = { errors: [], asked: [], ctx };
  ctx.setDefaultTimeout(20000);   // the Mac is shared and often busy
  await ctx.route(/^https?:/, async (r) => {
    const q = r.request(), u = new URL(q.url());
    if (u.origin === SITE) {
      const f = path.join(ROOT, u.pathname === "/" ? "index.html" : u.pathname);
      return fs.existsSync(f) && fs.statSync(f).isFile() ? r.fulfill({ contentType: MIME[f.split(".").pop()] || "application/octet-stream", body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: "" });
    }
    if (u.hostname === "micwyn.com") {
      out.asked.push(`${q.method()} ${u.pathname}`);
      if (micwyn && (u.pathname.startsWith("/api/mt/") || u.pathname.startsWith("/connect/"))) return micwyn.answer(r, q, u);
      if (u.pathname === "/api/discussed") return r.fulfill({ contentType: "application/json", headers: { "Access-Control-Allow-Origin": "*" }, body: '{"chapter":null,"verses":[],"mentions":[]}' });
      return r.fulfill({ contentType: "text/html", body: `<title>Micwyn</title>` });
    }
    return r.abort();
  });
  const seed = JSON.stringify(store);
  await ctx.addInitScript(([k, v]) => { if (location.origin === "https://mistertranslation.com" && !localStorage.getItem("seeded")) { localStorage.setItem("seeded", "1"); if (v !== "{}") localStorage.setItem(k, v); } Object.defineProperty(navigator, "share", { value: undefined, configurable: true }); }, [KEY, seed]);
  await ctx.grantPermissions(["clipboard-read", "clipboard-write"], { origin: SITE });
  out.open = async (file, page) => { const p = page || await ctx.newPage(); if (!page) p.on("pageerror", (e) => out.errors.push(e.message)); await p.goto(`${SITE}/${file}`); await p.waitForSelector(".v-tools"); return p; };
  return out;
}
const kept = (p) => p.evaluate((k) => JSON.parse(localStorage.getItem(k) || "{}"), KEY);
const bare = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, { ...(v.note ? { note: v.note } : {}), ...(v.color ? { color: v.color } : {}) }]));
const menu = async (p, id) => { await p.click(`#${id} .v-tools`); await p.waitForSelector(".v-menu"); };
const write = async (p, id, text) => { await menu(p, id); await p.click('.v-mi[data-act="note"]'); await p.fill(`#${id} .v-ta`, text); await p.click(`#${id} .v-save`); };

// Micwyn: its real connect page and notes API, for a signed-in member. down: how many of the next saves to lose, after or before they are kept.
process.chdir(FROM);
await import(path.join(FROM, "tests/helpers/packs.mjs"));   // Micwyn's words in Spanish
const { cardWorld, READER } = await import(path.join(FROM, "tests/helpers/card_pages.mjs"));
const api = await import(path.join(FROM, "functions/api/mt/[[path]].js")), connectPage = await import(path.join(FROM, "functions/connect/mister-translation.js"));
function micwyn({ noOpener = false } = {}) {
  const w = cardWorld(), m = { w, lose: "", saves: 0, noOpener,
    rows: () => Object.fromEntries(w.sqlite.prepare("SELECT ext_key, note, color, deleted_at FROM reading_notes WHERE ext_key IS NOT NULL").all().filter((r) => (r.note && !r.deleted_at) || r.color).map((r) => [r.ext_key, { ...(r.note && !r.deleted_at ? { note: r.note } : {}), ...(r.color ? { color: r.color } : {}) }])),
    set: (key, note) => w.q("UPDATE reading_notes SET note = ?, rev = rev + 1, ext_updated = ? WHERE ext_key = ?", note, Date.now() + 1000, key),
    async answer(r, q, u) {
      const req = () => new Request(u, { method: q.method(), headers: { ...q.headers(), ...(u.pathname.startsWith("/connect/") ? { origin: u.origin } : {}) }, ...(q.method() === "POST" ? { body: q.postDataBuffer() } : {}) });
      const send = async (res) => r.fulfill({ status: res.status, headers: Object.fromEntries(res.headers), body: (await res.text()).replace(noOpener ? "window.opener" : "\u0000", "null") });
      if (u.pathname.startsWith("/connect/")) return send(await connectPage[q.method() === "POST" ? "onRequestPost" : "onRequestGet"]({ request: req(), env: w.env, data: { user: READER, lang: "en" } }));
      const saving = u.pathname === "/api/mt/notes" && q.method() === "POST"; if (saving) m.saves++;
      if (saving && m.lose === "before") return r.abort();
      const res = await api.onRequest({ request: req(), env: w.env, params: { path: u.pathname.split("/").slice(3) }, data: {} });
      return saving && m.lose === "after" ? r.abort() : send(res);
    } };
  return m;
}
const connect = async (p, id = "v3-16") => {
  await menu(p, id); const [win] = await Promise.all([p.waitForEvent("popup"), p.click('.v-mi[data-act="connect"]')]);
  await win.waitForSelector(".mt-connect button"); await win.click(".mt-connect button", { noWaitAfter: true });
};
const said = async (p, re) => { await p.waitForFunction((x) => new RegExp(x).test((document.querySelector(".ml-toast") || {}).textContent || ""), re.source); };
const synced = async (p) => { await p.waitForFunction(() => window.mlSync); await p.evaluate(() => window.mlSync.sync()); };

// Selects from the first `a` in one verse to the end of the first `b` in another (or the same): what a drag or a long press leaves. line: ".eng"…
const select = (p, from, a, to = from, b = a, line = ".eng", line2 = line) => p.evaluate(([from, a, to, b, line, line2]) => {
  const at = (id, words, sel, end) => { const el = document.querySelector(`#${id} ${sel}`), w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let all = "", n; const nodes = []; while ((n = w.nextNode())) { nodes.push([n, all.length]); all += n.data; } let i = all.indexOf(words); if (i < 0) throw new Error(`no "${words}" in ${id}: ${all}`); if (end) i += words.length; const hit = nodes.filter(([x, s]) => s + (end ? -1 : 0) < i || s === i).pop(); return [hit[0], i - hit[1]]; };
  const r = document.createRange(); r.setStart(...at(from, a, line, false)); r.setEnd(...at(to, b, line2, true)); const s = getSelection(); s.removeAllRanges(); s.addRange(r); return s.toString();
}, [from, a, to, b, line, line2]);
const pop = async (p, ...what) => { await select(p, ...what); await p.waitForSelector(".v-pop"); };
const act = (p, name) => p.click(`.v-pop [data-act="${name}"]`), dye = (p, color) => p.click(`.v-pop [data-color="${color}"]`);
const marked = (p, id) => p.$$eval(`#${id} mark.v-w`, (l) => l.filter((m) => m.offsetParent).map((m) => [m.textContent, m.dataset.c || ""]));
const wordRows = (o) => Object.entries(o).filter(([k]) => k.includes("~"));
const opened = (p) => { const ready = p.evaluate(() => { window.went = []; window.open = (u) => { window.went.push(u); return null; }; }); return async () => { await ready; return p.evaluate(() => window.went); }; };

const checks = [];
const check = (name, f) => checks.push([name, f]);

// ---- as it was before Micwyn, and as it stays for a reader who never connects ----
check("a note and a colour are kept in the browser, shown again, edited and deleted", async () => {
  const r = await reader(), p = await r.open("john-3.html");
  await write(p, "v3-16", "loved\nso much");
  await menu(p, "v3-16"); await p.click('.v-sw[data-color="blue"]');
  assert.deepEqual(bare(await kept(p)), { [K16]: { note: "loved\nso much", color: "blue" } });
  await r.open("john-3.html", p);
  assert.equal(await p.textContent("#v3-16 .v-note-tx"), "loved\nso much"); assert.equal(await p.getAttribute("#v3-16", "data-hl"), "blue");
  await p.click("#v3-16 .v-note"); assert.equal(await p.inputValue("#v3-16 .v-ta"), "loved\nso much");
  await p.click("#v3-16 .v-del"); assert.deepEqual(bare(await kept(p)), { [K16]: { color: "blue" } });
  await menu(p, "v3-16"); await p.click('.v-sw[data-color=""]'); assert.deepEqual(await kept(p), {});
  assert.deepEqual(r.errors, []);
});
check("English and Spanish share one note; the Spanish page speaks Spanish", async () => {
  const r = await reader(), p = await r.open("john-3.html"); await write(p, "v3-16", "one verse");
  await r.open("john-3.es.html", p);
  assert.equal(await p.textContent("#v3-16 .v-note-tx"), "one verse");
  await menu(p, "v3-16"); assert.match(await p.textContent(".v-menu"), /Editar la nota privada/); await p.keyboard.press("Escape");
  await write(p, "v3-17", "en español"); await r.open("john-3.html", p);
  assert.equal(await p.textContent("#v3-17 .v-note-tx"), "en español");
  assert.deepEqual(Object.keys(await kept(p)).sort(), [K16, "/john-3.html#v3-17"]);
});
check("notes from before August, one notebook per edition, join with nothing lost", async () => {
  const r = await reader({ store: { "/john-3.es.html#v3-16": { note: "vieja", color: "rose", updated: 5 }, [K16]: { note: "new", updated: 9 }, "/genesis-1.es.html#v1": { note: "sola", updated: 1 }, "/genesis-1.html#chapter": { note: "whole chapter", updated: 2 } } });
  const p = await r.open("john-3.html");
  assert.deepEqual(bare(await kept(p)), { [K16]: { note: "new\n\nvieja", color: "rose" }, "/genesis-1.html#v1": { note: "sola" }, "/genesis-1.html#chapter": { note: "whole chapter" } });
});
check("copy, share and Share as image carry the verse and its own address, in both editions", async () => {
  const r = await reader(), p = await r.open("john-3.html"), clip = () => p.evaluate(() => navigator.clipboard.readText());
  // the name on the link the page presses to save the picture
  const save = async () => { await p.evaluate(() => { window.saved = ""; HTMLAnchorElement.prototype.click = function () { window.saved = /^blob:/.test(this.href) ? this.download : "not a picture"; }; }); await p.click(".ml-modal-row .v-btn:not(.v-cancel)"); await p.waitForFunction(() => window.saved); return p.evaluate(() => window.saved); };
  await p.evaluate(() => { const b = document.createElement("button"); b.className = "agv-bub agv-link"; b.textContent = "🔗 2"; document.querySelector("#v3-16 .v-tools").insertAdjacentElement("afterend", b); });   // as on a verse people talk about
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="copytext"]'); await p.waitForSelector(".ml-toast.show");
  assert.doesNotMatch(await clip(), /🔗/, "the count beside a verse is not its words");
  assert.match(await clip(), /\n— John 3:16, Mister Translation\nhttps:\/\/mistertranslation\.com\/v\/john-3-16\.html$/);
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="share"]'); await p.waitForTimeout(100); assert.equal(await clip(), `${SITE}/v/john-3-16.html`);
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="image"]');
  assert.match(await p.getAttribute(".ml-modal-img", "src"), /^data:image\/png;base64,.{5000}/);
  assert.equal(await save(), "john-3-16.png");
  await p.click(".ml-modal-row .v-cancel"); await r.open("john-3.es.html", p);
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="image"]');
  assert.equal(await save(), "john-3-16.es.png");
});
check("Discuss is offered on both editions and starts the public bar", async () => {
  const r = await reader(), p = await r.open("john-3.html");
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="discuss"]'); assert.equal(await p.textContent(".agv-ref"), "John 3:16");
  await r.open("john-3.es.html", p); 
  // since AR-1630 in Spanish too, on the same conversation as the English page's
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="discuss"]'); assert.equal(await p.textContent(".agv-ref"), "Juan 3:16"); assert.match(await p.textContent(".agv-bar"), /Comentar/);
  const go = opened(p); await p.click(".agv-go"); assert.match(decodeURIComponent((await go())[0]), /url=https:\/\/mistertranslation\.com\/john-3\.html#verse-16&s=scripture\/greek&ed=es$/);
  const chapter = await p.getAttribute(".notebtns-top [data-agorai-chapter]", "href"); assert.match(decodeURIComponent(chapter), /url=https:\/\/mistertranslation\.com\/john-3\.html&title=John 3&/);
});
check("Post this note publicly: the note is kept, and Micwyn opens on that verse's or the chapter's conversation with the words in the part no server sees", async () => {
  const r = await reader(), p = await r.open("john-3.html"), opened = []; await p.exposeFunction("opened", (u) => { opened.push(u); }); await p.evaluate(() => { window.open = (u) => { window.opened(u); return null; }; });
  const share = async (id, text) => { if (id === "chapter") await p.click(".notebtns-top button"); else { await menu(p, id); await p.click('.v-mi[data-act="note"]'); } const at = id === "chapter" ? ".ml-chap" : `#${id}`; await p.fill(`${at} .v-ta`, text); await p.click(`${at} .v-pub`); };
  await share("v3-16", "mine & yours"); await share("chapter", "the whole of it");
  assert.deepEqual(bare(await kept(p)), { [K16]: { note: "mine & yours" }, "/john-3.html#chapter": { note: "the whole of it" } });
  const [a, b] = opened.map((u) => new URL(u));
  assert.equal(a.searchParams.get("url"), `${SITE}/john-3.html#verse-16`); assert.equal(a.hash, "#draft=mine%20%26%20yours"); assert.equal(b.searchParams.get("url"), `${SITE}/john-3.html`); assert.equal(b.hash, "#draft=the%20whole%20of%20it");
  await r.open("john-3.es.html", p); await menu(p, "v3-17"); await p.click('.v-mi[data-act="note"]'); assert.equal(await p.textContent("#v3-17 .v-pub"), "💬 Publicar esta nota…");
});
check("a reader who hasn't connected: nothing about their notes is sent anywhere", async () => {
  const r = await reader(), p = await r.open("john-3.html"); await write(p, "v3-16", "mine"); await p.waitForTimeout(300);
  assert.deepEqual([...new Set(r.asked)], ["GET /api/discussed"]);
});

// ---- on this page since AR-1627 ----
check("the chapter's own note: first above verse 1, private, and an old one is back; both editions", async () => {
  const r = await reader({ store: { "/john-3.html#chapter": { note: "from the old panel", updated: 1 } } }), p = await r.open("john-3.html");
  assert.match(await p.textContent(".notebtns-top"), /^\s*📝 Private note on this chapter\s*💬 Discuss this chapter publicly/);
  assert.equal(await p.textContent(".ml-chap .v-note-tx"), "from the old panel");
  await p.click(".notebtns-top button"); assert.equal(await p.inputValue(".ml-chap .v-ta"), "from the old panel");
  await p.fill(".ml-chap .v-ta", "changed"); await p.click(".ml-chap .v-save");
  await r.open("john-3.es.html", p); assert.match(await p.textContent(".notebtns-top"), /📝 Nota privada sobre este capítulo\s*💬 Comentar este capítulo en público/); assert.equal(await p.textContent(".ml-chap .v-note-tx"), "changed");
});
check("the menu: Note, Ask Micwyn, Discuss, then sharing; Ask carries the verse and asks nothing by itself", async () => {
  const r = await reader(), p = await r.open("john-3.html"); await menu(p, "v3-16");
  assert.deepEqual(await p.$$eval(".v-mi", (l) => l.map((b) => b.dataset.act)), ["note", "ask", "discuss", "share", "image", "copytext", "connect"]);
  const [ask] = await Promise.all([p.waitForEvent("popup"), p.click('.v-mi[data-act="ask"]')]); await ask.waitForLoadState();
  assert.match(new URL(ask.url()).searchParams.get("q"), /“.{30,}”\n\n\[John 3:16\]\(https:\/\/mistertranslation\.com\/john-3\.html#v3-16\)$/);
});
check("two tabs: writing in one never drops what the other wrote", async () => {
  const r = await reader(), a = await r.open("john-3.html"), b = await r.open("john-3.html");
  await write(a, "v3-16", "tab a"); await write(b, "v3-17", "tab b"); assert.equal(await b.textContent("#v3-16 .v-note-tx"), "tab a");
  assert.equal(Object.keys(await kept(a)).length, 2);
});

// ---- words selected in a verse (AR-1630) ----
const G4 = "/genesis-1.html#v4", WHOLE = { [G4]: { note: "the whole verse", color: "blue", updated: 7 }, "/genesis-1.html#v5": { color: "green", updated: 8 }, "/genesis-1.html#chapter": { note: "chapter", updated: 9 }, "/psalms-23.html#v23-1": { note: "elsewhere", updated: 3 } };
const untouched = async (p) => { const now = await kept(p); for (const k of Object.keys(WHOLE)) assert.deepEqual(now[k], WHOLE[k], k); };
check("select “light was good”: the card opens; colour, note and removal are on those words, and nothing already saved changes", async () => {
  const r = await reader({ store: WHOLE }), p = await r.open("genesis-1.html"), before = await p.textContent("#v4 .eng");
  await pop(p, "v4", "light was good");
  assert.match(await p.textContent(".v-pop"), /Genesis 1:4 light was good.*📝 Private note✨ Ask Micwyn💬 Discuss publicly/s);
  await dye(p, "amber"); assert.deepEqual(await marked(p, "v4"), [["light was good", "amber"]]); assert.equal(await p.locator(".v-pop").count(), 0);
  let [[key, row], ...more] = wordRows(await kept(p)); assert.equal(more.length, 0); assert.match(key, /^\/genesis-1\.html#v4~e[a-z0-9]{8}$/);
  assert.deepEqual({ ...row, updated: 0 }, { quote: "light was good", before: "God saw that the ", after: ", and God separated the light from the d", color: "amber", updated: 0 }); await untouched(p);
  assert.equal(await p.textContent("#v4 .eng"), before, "the verse reads the same");
  await pop(p, "v4", "light was good"); await act(p, "note"); assert.equal(await p.textContent("#v4 .v-editor .v-wq"), "“light was good”");
  await p.fill("#v4 .v-ta", "good, tov"); await p.click("#v4 .v-save");
  assert.equal(wordRows(await kept(p)).length, 1, "the same words are one row"); assert.equal(await p.textContent("#v4 .v-wn .v-note-tx"), "“light was good”good, tov"); assert.equal(await p.textContent("#v4 .v-note:not(.v-wn) .v-note-tx"), "the whole verse");
  await r.open("genesis-1.html", p); assert.deepEqual(await marked(p, "v4"), [["light was good", "amber"]]);
  await menu(p, "v4"); await p.click('.v-mi[data-act="copytext"]'); await p.waitForSelector(".ml-toast.show"); assert.match(await p.evaluate(() => navigator.clipboard.readText()), /^God saw that the light was good, and God separated the light from the darkness\.\n— Genesis 1:4/);
  await p.click("#v4 mark.v-w"); await p.waitForSelector(".v-pop"); await dye(p, ""); assert.deepEqual(await marked(p, "v4"), [["light was good", ""]]);
  await p.click("#v4 .v-wn"); await p.click("#v4 .v-del"); assert.deepEqual(await kept(p), WHOLE); assert.deepEqual(await marked(p, "v4"), []); assert.equal(await p.locator(".v-wn").count(), 0);
  assert.deepEqual(r.errors, []); assert.deepEqual([...new Set(r.asked)], ["GET /api/discussed"], "and nothing was sent");
});
check("words across a link, and words that come twice in a verse, are marked where they were selected", async () => {
  const r = await reader(), p = await r.open("genesis-1.html");
  await pop(p, "v4", "God separated the light"); await dye(p, "rose"); await r.open("genesis-1.html", p);
  assert.equal((await marked(p, "v4")).map(([t]) => t).join(""), "God separated the light"); assert.equal(await p.locator("#v4 .eng a.eterm").count(), 1);
  // "the light" stands twice in the verse: mark the second
  await pop(p, "v4", "light from the darkness"); await dye(p, "green"); await r.open("genesis-1.html", p); assert.deepEqual((await marked(p, "v4")).filter(([, c]) => c === "green").map(([t]) => t).join(""), "light from the darkness");
  await p.evaluate(() => localStorage.setItem("ml-annotations-v1", JSON.stringify({ "/genesis-1.html#v4~e0000cccc": { quote: "the light", before: "and God separated ", after: " from the darkness.", color: "blue", updated: 1 } })));
  await r.open("genesis-1.html", p); assert.match(await p.evaluate(() => { const m = document.querySelector("#v4 mark.v-w"); return m.nextSibling.textContent; }), /^ from the darkness/);
});
check("over several verses it belongs to the verses: their colour, one note for the run; triple-click is one verse", async () => {
  const r = await reader(), p = await r.open("genesis-1.html");
  await pop(p, "v4", "light was good", "v6", "waters"); assert.equal((await p.textContent(".v-pop .v-menu-ref")).trim(), "Genesis 1:4–6"); await dye(p, "green");
  assert.deepEqual(bare(await kept(p)), { [G4]: { color: "green" }, "/genesis-1.html#v5": { color: "green" }, "/genesis-1.html#v6": { color: "green" } });
  await pop(p, "v4", "light was good", "v6", "waters"); await act(p, "note"); await p.fill("#v6 .v-ta", "three verses"); await p.click("#v6 .v-save");
  assert.equal(await p.textContent("#v6 .v-wn .v-note-tx"), "Genesis 1:4–6three verses"); const [[, row]] = wordRows(await kept(p)); assert.equal(row.to, 6);
  await pop(p, "v4", "God saw", "v6", "waters"); await act(p, "note"); assert.equal(await p.inputValue("#v6 .v-ta"), "three verses", "the same run, the same note"); await p.click("#v6 .v-cancel:not(.v-pub)");
  await p.click("#v3 .eng", { clickCount: 3, position: { x: 30, y: 10 } }); await p.waitForSelector(".v-pop"); assert.equal((await p.textContent(".v-pop .v-menu-ref")).trim(), "Genesis 1:3");
});
check("a real drag with the mouse opens it on release; a click elsewhere, Escape or Select All leaves none", async () => {
  const r = await reader(), p = await r.open("genesis-1.html"), b = await p.locator("#v3 .eng").boundingBox();
  await p.mouse.move(b.x + 20, b.y + 14); await p.mouse.down(); await p.mouse.move(b.x + 140, b.y + 14, { steps: 5 }); await p.waitForTimeout(500); assert.equal(await p.locator(".v-pop").count(), 0, "not while the button is down");
  await p.mouse.up(); await p.waitForSelector(".v-pop"); const c = await p.locator(".v-pop").boundingBox(); assert.ok(c.y > b.y + 14 || c.y + c.height < b.y, "clear of the words");
  await p.mouse.click(b.x + 300, b.y + 14); await p.waitForSelector(".v-pop", { state: "detached" });
  await pop(p, "v4", "light was good"); await p.keyboard.press("Escape"); assert.equal(await p.locator(".v-pop").count(), 0);
  await p.evaluate(() => getSelection().selectAllChildren(document.body)); await p.waitForTimeout(500); assert.equal(await p.locator(".v-pop").count(), 0);
});
check("Ask carries the words and the verse; Discuss goes to the verse's own conversation, the words only in the part no server sees", async () => {
  const r = await reader(), p = await r.open("genesis-1.html"), went = opened(p); await went();
  await pop(p, "v4", "light was good"); await act(p, "ask"); await pop(p, "v4", "light was good"); await act(p, "discuss"); await pop(p, "v4", "light was good", "v6", "waters"); await act(p, "discuss");
  const [ask, one, run] = (await went()).map((u) => new URL(u));
  assert.equal(ask.searchParams.get("q"), "\n\n“light was good”\n\n[Genesis 1:4](https://mistertranslation.com/genesis-1.html#v4)");
  assert.equal(one.searchParams.get("url"), `${SITE}/genesis-1.html#verse-4`); assert.equal(decodeURIComponent(one.hash), "#draft=“light was good”\n\n");
  assert.equal(run.searchParams.get("url"), `${SITE}/genesis-1.html#verses-4-6`); assert.equal(run.hash, "");
  await pop(p, "v4", "light was good"); await act(p, "note"); await p.fill("#v4 .v-ta", "tov"); await p.click("#v4 .v-pub"); assert.equal(decodeURIComponent(new URL((await went())[3]).hash), "#draft=“light was good”\n\ntov");
});
check("the other edition, both ways: the note shows on its verse with its own words quoted, nothing is marked there, and it is still one notebook", async () => {
  const r = await reader(), p = await r.open("genesis-1.html");
  await pop(p, "v4", "light was good"); await act(p, "note"); await p.fill("#v4 .v-ta", "english words"); await p.click("#v4 .v-save"); await pop(p, "v4", "darkness"); await dye(p, "rose");
  await r.open("genesis-1.es.html", p); assert.deepEqual(await marked(p, "v4"), []); assert.deepEqual(await p.$$eval("#v4 .v-wn .v-note-tx", (l) => l.map((x) => x.textContent)), ["“light was good”english words", "“darkness”"]);
  await pop(p, "v4", "la luz era buena", "v4", "la luz era buena", ".esp"); assert.match(await p.textContent(".v-pop"), /Génesis 1:4 la luz era buena.*Nota privada.*Preguntar a Micwyn.*Comentar en público/s);
  await act(p, "note"); await p.fill("#v4 .v-ta", "palabras"); await p.click("#v4 .v-save"); assert.deepEqual(await marked(p, "v4"), [["la luz era buena", ""]]);
  await r.open("genesis-1.html", p); assert.deepEqual((await marked(p, "v4")).map(([t]) => t), ["light was good", "darkness"]); assert.deepEqual(await p.$$eval("#v4 .v-wn .v-note-tx", (l) => l.map((x) => x.textContent)), ["“light was good”english words", "“la luz era buena”palabras"]);
  await p.click("#v4 .v-wn:last-child"); assert.equal(await p.inputValue("#v4 .v-ta"), "palabras"); await p.fill("#v4 .v-ta", "palabras 2"); await p.click("#v4 .v-save");
  assert.equal(wordRows(await kept(p)).length, 3); assert.ok(wordRows(await kept(p)).some(([k, v]) => /~s/.test(k) && v.note === "palabras 2" && v.quote === "la luz era buena"));
});
check("a revised verse: words no longer there are never dropped or guessed at; Hebrew words work in both editions", async () => {
  const gone = "/genesis-1.html#v4~e0000aaaa", hl = "/genesis-1.html#v3~e0000bbbb", store = { [gone]: { quote: "brightness was fine", before: "that the ", after: ", and", note: "still mine", updated: 1 }, [hl]: { quote: "Let light be made", color: "blue", updated: 2 } };
  const r = await reader({ store }), p = await r.open("genesis-1.html");
  assert.deepEqual(await marked(p, "v4"), []); assert.equal(await p.textContent("#v4 .v-wn .v-note-tx"), "“brightness was fine”still mine"); assert.equal(await p.textContent("#v3 .v-wn .v-note-tx"), "“Let light be made”"); assert.deepEqual(await kept(p), store);
  await p.click("#v3 .v-wn"); await p.waitForSelector(".v-pop"); await dye(p, ""); assert.deepEqual(Object.keys(await kept(p)), [gone]);
  await pop(p, "v4", "הָאוֹר", "v4", "הָאוֹר", ".heb"); await dye(p, "purple"); await r.open("genesis-1.es.html", p); assert.deepEqual(await marked(p, "v4"), [["הָאוֹר", "purple"]]);
});
check("a phone: the card keeps to the bottom, above the tab bar and clear of the words, and its buttons work though the tap drops the selection", async () => {
  const r = await reader({ phone: true }), p = await r.open("genesis-1.html");
  for (const id of ["v4", "v12", "v30"]) {
    await p.evaluate((id) => document.getElementById(id).scrollIntoView({ block: "center" }), id); await pop(p, id, (await p.textContent(`#${id} .eng`)).trim().split(" ").slice(2, 5).join(" "));
    const [c, bar, words] = await p.evaluate(() => [".v-pop", ".mt-tabbar"].map((s) => document.querySelector(s).getBoundingClientRect()).concat(getSelection().getRangeAt(0).getBoundingClientRect()).map((r) => ({ top: r.top, bottom: r.bottom, left: r.left, right: r.right })));
    assert.ok(c.bottom <= bar.top, `${id}: above the tab bar`); assert.ok(c.left >= 0 && c.right <= 390); assert.ok(c.top > words.bottom + 60 || c.bottom < words.top - 60, `${id}: room for the system's menu`);
    assert.ok(await p.$$eval(".v-pop .v-mi", (l) => l.every((b) => b.offsetHeight >= 44)));
    await p.evaluate(() => getSelection().removeAllRanges()); await p.waitForSelector(".v-pop", { state: "detached" });
  }
  await p.evaluate(() => { document.getElementById("v4").scrollIntoView({ block: "center" }); document.addEventListener("touchstart", () => getSelection().removeAllRanges(), { capture: true }); });
  await pop(p, "v4", "light was good"); await p.tap('.v-pop [data-color="amber"]'); assert.deepEqual(await marked(p, "v4"), [["light was good", "amber"]]);
  await pop(p, "v4", "light was good"); await p.tap('.v-pop [data-act="note"]'); assert.ok(await p.locator("#v4 .v-ta").isVisible());
  assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "nothing sticks out sideways");
});

// ---- with a Micwyn account ----
check("words selected in a verse travel to another device whole; an edit on Micwyn comes back to the same words; whole-verse rows are untouched", async () => {
  const m = micwyn(), one = await reader({ store: WHOLE, micwyn: m }), a = await one.open("genesis-1.html"); await connect(a, "v4"); await said(a, /moved/);
  await pop(a, "v4", "light was good"); await dye(a, "amber"); await pop(a, "v4", "light was good", "v6", "waters"); await act(a, "note"); await a.fill("#v6 .v-ta", "a run"); await a.click("#v6 .v-save"); await synced(a); await untouched(a);
  const two = await reader({ micwyn: m }), b = await two.open("genesis-1.html"); await connect(b, "v4"); await said(b, /onnected/);
  assert.deepEqual(await kept(b), await kept(a)); assert.deepEqual(await marked(b, "v4"), [["light was good", "amber"]]); assert.equal(await b.textContent("#v6 .v-wn .v-note-tx"), "Genesis 1:4–6a run");
  const [key] = wordRows(await kept(a)).find(([, v]) => v.quote === "light was good"); m.set(key, "written on Micwyn"); await synced(b); await synced(a);
  for (const x of [a, b]) { assert.equal(await x.textContent("#v4 .v-wn .v-note-tx"), "“light was good”written on Micwyn"); assert.equal((await kept(x))[key].quote, "light was good"); }
  await b.click("#v4 mark.v-w"); await dye(b, ""); await b.click("#v4 .v-wn"); await b.click("#v4 .v-del"); await synced(b); await synced(a); assert.equal((await kept(a))[key], undefined); assert.deepEqual(await marked(a, "v4"), []); await untouched(a); await untouched(b);
  const n = m.saves; await synced(a); await synced(b); assert.equal(m.saves, n, "nothing left to send"); assert.deepEqual([...one.errors, ...two.errors], []);
});
check("the connect box opens in the page's language", async () => {
  for (const [file, lang] of [["john-3.es.html", "es"], ["john-3.html", "en"]]) {
    const r = await reader({ micwyn: micwyn() }), p = await r.open(file); await menu(p, "v3-16"); const [win] = await Promise.all([p.waitForEvent("popup"), p.click('.v-mi[data-act="connect"]')]);
    await win.waitForSelector(".mt-connect button"); assert.equal(new URL(win.url()).searchParams.get("in"), lang); assert.match(await win.textContent(".mt-connect h1"), lang === "es" ? /Conectar/ : /Connect/);
  }
});
const OLD = { [K16]: { note: "  loved\n\n“so” much 📝 <b>", color: "rose", updated: 7 }, "/genesis-1.html#v1": { color: "green", updated: 8 }, "/genesis-1.html#chapter": { note: "x".repeat(60000), updated: 9 }, "/psalms-23.es.html#v23-1": { note: "vieja", updated: 3 } };
const JOINED = { ...bare(OLD), "/psalms-23.html#v23-1": { note: "vieja" } }; delete JOINED["/psalms-23.es.html#v23-1"];
check("connecting carries everything over exactly, says how much, and changes nothing here", async () => {
  const m = micwyn(), r = await reader({ store: OLD, micwyn: m }), p = await r.open("john-3.html"), was = await kept(p);
  await connect(p); await said(p, /^3 notes and 2 highlights moved to your account$/);
  assert.deepEqual(m.rows(), JOINED); assert.deepEqual(await kept(p), was);
  await menu(p, "v3-16"); assert.match(await p.textContent(".v-menu"), /Kept in your Micwyn account/); await p.keyboard.press("Escape");
  const n = m.saves; await synced(p); await synced(p); assert.equal(m.saves, n, "nothing left to send");
  assert.deepEqual(r.errors, []);
});
check("when a sign-in page cuts the windows apart, the code comes back in the address, and is wiped from it", async () => {
  const m = micwyn({ noOpener: true }), r = await reader({ store: { [K16]: { note: "mine", updated: 1 } }, micwyn: m }), p = await r.open("john-3.html");
  await menu(p, "v3-16"); const [win] = await Promise.all([p.waitForEvent("popup"), p.click('.v-mi[data-act="connect"]')]);
  await win.click(".mt-connect button", { noWaitAfter: true }); await said(win, /1 note and 0 highlights moved/);
  assert.equal(win.url(), `${SITE}/john-3.html`); assert.deepEqual(m.rows(), { [K16]: { note: "mine" } });
  await p.goto(`${SITE}/john-3.html#micwyn=forged.code`); await p.waitForTimeout(300); assert.deepEqual(m.rows(), { [K16]: { note: "mine" } });
});
check("a second device: both notes on one verse are kept, each other verse is filled in, and edits and deletions travel", async () => {
  const m = micwyn(), one = await reader({ store: { [K16]: { note: "phone", color: "blue", updated: 5 }, "/john-3.html#v3-1": { note: "only phone", updated: 5 } }, micwyn: m }), a = await one.open("john-3.html");
  await connect(a); await said(a, /moved/);
  const two = await reader({ store: { [K16]: { note: "laptop", updated: 9 }, "/john-3.html#v3-2": { color: "amber", updated: 9 } }, micwyn: m }), b = await two.open("john-3.html");
  await connect(b); await said(b, /1 note and 1 highlight moved/); await synced(a);
  const both = { [K16]: { note: "laptop\n\nphone", color: "blue" }, "/john-3.html#v3-1": { note: "only phone" }, "/john-3.html#v3-2": { color: "amber" } };
  for (const x of [m.rows(), bare(await kept(a)), bare(await kept(b))]) assert.deepEqual(x, both);
  assert.equal(await a.textContent("#v3-16 .v-note-tx"), "laptop\n\nphone"); assert.equal(await a.getAttribute("#v3-2", "data-hl"), "amber");
  await a.click("#v3-1 .v-note"); await a.click("#v3-1 .v-del"); await synced(a); await synced(b);
  assert.equal((await kept(b))["/john-3.html#v3-1"], undefined); assert.equal(await b.locator("#v3-1 .v-note").count(), 0);
  m.set(K16, "edited on Micwyn"); await synced(b); assert.equal(await b.textContent("#v3-16 .v-note-tx"), "edited on Micwyn");
  await synced(a); m.set(K16, "again on Micwyn"); await a.click("#v3-16 .v-note"); await a.fill("#v3-16 .v-ta", "and here"); await synced(a); await a.click("#v3-16 .v-save"); await synced(a);
  assert.match((await kept(a))[K16].note, /again on Micwyn/); assert.match(m.rows()[K16].note, /and here/); assert.equal((await kept(a))[K16].note, m.rows()[K16].note);
});
check("cut off partway, before or after Micwyn kept it: nothing lost here, nothing doubled there", async () => {
  for (const lose of ["before", "after"]) {
    const m = micwyn(), r = await reader({ store: OLD, micwyn: m }), p = await r.open("john-3.html"), was = await kept(p); m.lose = lose;
    await connect(p); await said(p, /hasn't saved all your notes yet/); assert.deepEqual(await kept(p), was);
    m.lose = ""; await r.open("john-3.html", p); await said(p, /3 notes and 2 highlights moved/); assert.deepEqual(m.rows(), JOINED); assert.deepEqual(await kept(p), was);
  }
});
check("disconnecting, here or on Micwyn, leaves every note in the browser; another account never empties it", async () => {
  const m = micwyn(), r = await reader({ store: OLD, micwyn: m }), p = await r.open("john-3.html"), was = await kept(p);
  await connect(p); await said(p, /moved/); await menu(p, "v3-16"); await p.click('.v-mi[data-act="disconnect"]'); await said(p, /still in this browser/);
  assert.deepEqual(await kept(p), was); assert.equal(m.w.sqlite.prepare("SELECT COUNT(*) AS n FROM mt_tokens").get().n, 0);
  m.w.q("DELETE FROM reading_notes"); await connect(p); await said(p, /moved/); assert.deepEqual(await kept(p), was); assert.deepEqual(m.rows(), JOINED);
  m.w.q("DELETE FROM mt_tokens"); await synced(p); await said(p, /Micwyn was disconnected/); assert.deepEqual(await kept(p), was);
  await write(p, "v3-17", "after"); assert.equal((await kept(p))["/john-3.html#v3-17"].note, "after");
});
// AR-1630: what they wrote and coloured in the Bibles of Micwyn's Library.
const library = async (m) => {
  const ref = (sql, ...a) => m.w.env.REFERENCE.prepare(sql).bind(...a).run(), v = (...ns) => ns.map((n) => `3:${n} Words of verse ${n}.`).join("\n\n");
  await ref("INSERT INTO stacks_catalog (id, title, author, lang, tkey, cats, rank) VALUES (5001, 'The Bible, American Standard Version, Book 43: John', '', 'en', 'k', 'scripture', 1)");
  await ref("INSERT INTO stacks_pages (book_id, n, title, body) VALUES (5001, 3, 'Chapter 3', ?1)", v(15, 16, 17, 36));
  m.w.q("INSERT INTO reading_notes (user_id, folder, book, chapter, verse_from, verse_to, page, title, quote, note, created_at, updated_at) VALUES (9502, 'scripture', 'john', 3, 16, 17, '/read/5001/3', 'The Bible, American Standard Version, Book 43: John', 'Words of', 'from the <b>Library</b>', 1, 1)");
  m.w.q("INSERT INTO book_highlights (user_id, book_id, page, para_start, off_start, para_end, off_end, quote, color, note, created_at, updated_at) VALUES (9502, 5001, 3, 0, 0, 0, 9, 'Words of', 'yellow', '', 1, 1)");
  m.w.q("INSERT INTO reading_notes (user_id, folder, page, title, quote, note, created_at, updated_at) VALUES (9502, 'reading', '/t/7500', 'herons', 'q', 'not a verse', 1, 1)");
};
const lib = (p, id) => p.$$eval(`#${id} .v-lib`, (l) => l.map((x) => x.textContent.replace(/\s+/g, " ").trim())), tint = (p, id) => p.$eval(`#${id}`, (v) => getComputedStyle(v).backgroundColor);
check("notes and highlights from Micwyn's Library show on their verses, to read, and are never put in this browser's notebook", async () => {
  const m = micwyn(); await library(m);
  const r = await reader({ store: { [K16]: { note: "mine", updated: 5 } }, micwyn: m }), p = await r.open("john-3.html"), was = await kept(p), plain = await tint(p, "v3-15");
  await connect(p); await p.waitForSelector("#v3-17 .v-lib");
  assert.match((await lib(p, "v3-17"))[0], /from the <b>Library<\/b>/); assert.deepEqual(await lib(p, "v3-16"), [], "once, under the last of its verses");
  assert.equal(await p.getAttribute("#v3-17 .v-lib a", "href"), "https://x/read/5001/3?peek=1#note-1".replace("note-1", (await p.getAttribute("#v3-17 .v-lib a", "href")).split("#")[1]));
  assert.notEqual(await tint(p, "v3-15"), plain); assert.equal(await p.getAttribute("#v3-15", "data-hl"), null, "not this notebook's colour");
  assert.doesNotMatch(await p.textContent("body"), /not a verse/);
  await synced(p); assert.deepEqual(await kept(p), was); assert.deepEqual(Object.keys(m.rows()), [K16]);
  // The reader's own colour wins, and taking it off gives the Library's back.
  const theirs = await tint(p, "v3-15"); await menu(p, "v3-15"); await p.click('.v-sw[data-color="blue"]'); await p.waitForFunction(() => getComputedStyle(document.querySelector("#v3-15")).backgroundColor.startsWith("rgba(74, 159, 212"));
  await menu(p, "v3-15"); await p.click('.v-sw[data-color=""]'); await p.mouse.move(0, 0); await p.waitForFunction((c) => getComputedStyle(document.querySelector("#v3-15")).backgroundColor === c, theirs);
  // Their own note on the same verse is written, shown and deleted as ever.
  await write(p, "v3-17", "mine too"); assert.equal(await p.textContent("#v3-17 .v-note-tx"), "mine too"); assert.equal((await lib(p, "v3-17")).length, 1);
  await menu(p, "v3-17"); await p.click('.v-mi[data-act="copytext"]'); await p.waitForSelector(".ml-toast.show"); assert.doesNotMatch(await p.evaluate(() => navigator.clipboard.readText()), /Library|mine/);
  assert.deepEqual(r.errors, []);
});
check("one from a Bible that numbers the chapter differently goes with the chapter, never on a verse", async () => {
  const m = micwyn(), ref = (sql, ...a) => m.w.env.REFERENCE.prepare(sql).bind(...a).run();
  await ref("INSERT INTO stacks_catalog (id, title, author, lang, tkey, cats, rank) VALUES (5002, 'La Bible, J. N. Darby, Livre 19: Psaumes', '', 'fr', 'k2', 'scripture', 1)");
  await ref("INSERT INTO stacks_pages (book_id, n, title, body) VALUES (5002, 51, 'Chapitre 51', '51:1 a\n\n51:3 b\n\n51:21 c')");
  m.w.q("INSERT INTO reading_notes (user_id, folder, book, chapter, verse_from, verse_to, page, title, quote, note, created_at, updated_at) VALUES (9502, 'scripture', 'psalms', 51, 3, 3, '/read/5002/51', 'La Bible, J. N. Darby, Livre 19: Psaumes', 'b', 'aie pitié', 1, 1)");
  const r = await reader({ micwyn: m }), p = await r.open("psalms-51.html"); await connect(p, await p.$eval(".vrs", (v) => v.id)); await p.waitForSelector(".v-lib");
  assert.equal(await p.locator(".ml-chap .v-lib").count(), 1); assert.equal(await p.locator(".vrs .v-lib").count(), 0);
  assert.match(await p.textContent(".ml-chap .v-lib"), /aie pitié.*From Micwyn's Library · 51:3 · La Bible, J\. N\. Darby/);
});
check("they show in the Spanish edition, on a phone, and go when the account does", async () => {
  const m = micwyn(); await library(m);
  const r = await reader({ micwyn: m, phone: true }), p = await r.open("john-3.html"); await connect(p); await p.waitForSelector("#v3-17 .v-lib");
  await r.open("john-3.es.html", p); await p.waitForSelector("#v3-17 .v-lib"); assert.match((await lib(p, "v3-17"))[0], /Biblioteca de Micwyn · 3:16-17/);
  assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), "no sideways scroll");
  await r.open("genesis-1.html", p); await synced(p); assert.equal(await p.locator(".v-lib").count(), 0);
  await r.open("john-3.html", p); await p.waitForSelector("#v3-17 .v-lib"); await menu(p, "v3-16"); await p.click('.v-mi[data-act="disconnect"]'); await said(p, /still in this browser/);
  assert.equal(await p.locator(".v-lib, .vrs[data-lib]").count(), 0); assert.deepEqual(r.errors, []);
});
check("an account that suddenly comes back empty doesn't empty the browser", async () => {
  const store = Object.fromEntries(Array.from({ length: 60 }, (_, i) => [`/psalms-${i + 1}.html#v${i + 1}-1`, { note: `n${i}`, updated: i + 1 }]));
  const m = micwyn(), r = await reader({ store, micwyn: m }), p = await r.open("john-3.html"); await connect(p); await said(p, /60 notes/);
  m.w.q("DELETE FROM reading_notes"); await synced(p); assert.equal(Object.keys(await kept(p)).length, 60); assert.equal(Object.keys(m.rows()).length, 60);
});


let bad = 0; const only = process.argv[2];
await Promise.all([0, 1, 2].map(async (lane) => { for (let i = lane; i < checks.length; i += 3) { const [name, f] = checks[i]; if (only && !name.includes(only)) continue; try { await f(); console.log(`✔ ${name}`); } catch (e) { bad++; console.log(`✖ ${name}\n   ${String(e.stack).slice(0, 700)}`); } } }));
await browser.close(); console.log(bad ? `${bad} failed` : "all passed"); process.exit(bad ? 1 : 0);
