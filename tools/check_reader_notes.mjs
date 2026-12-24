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
async function reader({ store = {}, micwyn = null } = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1100, height: 850 }, serviceWorkers: "block" }), out = { errors: [], asked: [], ctx };
  ctx.setDefaultTimeout(6000);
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
  await menu(p, "v3-16"); assert.match(await p.textContent(".v-menu"), /Editar la nota/); await p.keyboard.press("Escape");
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
check("Discuss is offered on the English page and starts the public bar", async () => {
  const r = await reader(), p = await r.open("john-3.html");
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="discuss"]'); assert.equal(await p.textContent(".agv-ref"), "John 3:16");
  await r.open("john-3.es.html", p); await menu(p, "v3-16"); assert.equal(await p.locator('.v-mi[data-act="discuss"]').count(), 0);
});
check("Share in the discussion: the note is kept, and Micwyn opens on that verse's or the chapter's conversation with the words in the part no server sees", async () => {
  const r = await reader(), p = await r.open("john-3.html"), opened = []; await p.exposeFunction("opened", (u) => { opened.push(u); }); await p.evaluate(() => { window.open = (u) => { window.opened(u); return null; }; });
  const share = async (id, text) => { if (id === "chapter") await p.click(".notebtns-top button"); else { await menu(p, id); await p.click('.v-mi[data-act="note"]'); } const at = id === "chapter" ? ".ml-chap" : `#${id}`; await p.fill(`${at} .v-ta`, text); await p.click(`${at} .v-pub`); };
  await share("v3-16", "mine & yours"); await share("chapter", "the whole of it");
  assert.deepEqual(bare(await kept(p)), { [K16]: { note: "mine & yours" }, "/john-3.html#chapter": { note: "the whole of it" } });
  const [a, b] = opened.map((u) => new URL(u));
  assert.equal(a.searchParams.get("url"), `${SITE}/john-3.html#verse-16`); assert.equal(a.hash, "#draft=mine%20%26%20yours"); assert.equal(b.searchParams.get("url"), `${SITE}/john-3.html`); assert.equal(b.hash, "#draft=the%20whole%20of%20it");
  await r.open("john-3.es.html", p); await menu(p, "v3-17"); await p.click('.v-mi[data-act="note"]'); assert.equal(await p.locator(".v-pub").count(), 0);
});
check("a reader who hasn't connected: nothing about their notes is sent anywhere", async () => {
  const r = await reader(), p = await r.open("john-3.html"); await write(p, "v3-16", "mine"); await p.waitForTimeout(300);
  assert.deepEqual([...new Set(r.asked)], ["GET /api/discussed"]);
});

// ---- on this page since AR-1627 ----
check("the chapter's own note: first above verse 1, private, and an old one is back; both editions", async () => {
  const r = await reader({ store: { "/john-3.html#chapter": { note: "from the old panel", updated: 1 } } }), p = await r.open("john-3.html");
  assert.match(await p.textContent(".notebtns-top"), /^\s*📝 Note on this chapter\s*💬 Discuss this chapter/);
  assert.equal(await p.textContent(".ml-chap .v-note-tx"), "from the old panel");
  await p.click(".notebtns-top button"); assert.equal(await p.inputValue(".ml-chap .v-ta"), "from the old panel");
  await p.fill(".ml-chap .v-ta", "changed"); await p.click(".ml-chap .v-save");
  await r.open("john-3.es.html", p); assert.match(await p.textContent(".notebtns-top"), /Nota sobre este capítulo/); assert.equal(await p.textContent(".ml-chap .v-note-tx"), "changed");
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

// ---- with a Micwyn account ----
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
check("an account that suddenly comes back empty doesn't empty the browser", async () => {
  const store = Object.fromEntries(Array.from({ length: 60 }, (_, i) => [`/psalms-${i + 1}.html#v${i + 1}-1`, { note: `n${i}`, updated: i + 1 }]));
  const m = micwyn(), r = await reader({ store, micwyn: m }), p = await r.open("john-3.html"); await connect(p); await said(p, /60 notes/);
  m.w.q("DELETE FROM reading_notes"); await synced(p); assert.equal(Object.keys(await kept(p)).length, 60); assert.equal(Object.keys(m.rows()).length, 60);
});


let bad = 0; const only = process.argv[2];
await Promise.all([0, 1, 2].map(async (lane) => { for (let i = lane; i < checks.length; i += 3) { const [name, f] = checks[i]; if (only && !name.includes(only)) continue; try { await f(); console.log(`✔ ${name}`); } catch (e) { bad++; console.log(`✖ ${name}\n   ${String(e.stack).slice(0, 700)}`); } } }));
await browser.close(); console.log(bad ? `${bad} failed` : "all passed"); process.exit(bad ? 1 : 0);
