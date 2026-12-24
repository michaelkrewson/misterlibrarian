// Checks reader-notes.js in a real (headless) Chrome on this folder's own pages: verse notes and highlights, the one notebook the English
// and Spanish editions share, the old per-edition notes joining it, sharing, and (AR-1627) keeping it all in a Micwyn account.
// Nothing leaves the machine: every page and file is served from here, and Micwyn is played by the few lines below.
//   node tools/check_reader_notes.mjs            all of it, under a minute
// Playwright is borrowed from the Micwyn repo (PLAYWRIGHT_FROM=<folder with node_modules>, default ../agorai).
import fs from "node:fs"; import path from "node:path"; import assert from "node:assert/strict"; import { createRequire } from "node:module"; import { createHash } from "node:crypto";
const ROOT = path.resolve(import.meta.dirname, ".."), FROM = process.env.PLAYWRIGHT_FROM || path.resolve(ROOT, "../agorai");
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
  await menu(p, "v3-16"); await p.click('.v-mi[data-act="copytext"]'); await p.waitForSelector(".ml-toast.show");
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
check("a reader who hasn't connected: nothing about their notes is sent anywhere", async () => {
  const r = await reader(), p = await r.open("john-3.html"); await write(p, "v3-16", "mine"); await p.waitForTimeout(300);
  assert.deepEqual([...new Set(r.asked)], ["GET /api/discussed"]);
});
//NEW

let bad = 0; const only = process.argv[2];
await Promise.all([0, 1, 2].map(async (lane) => { for (let i = lane; i < checks.length; i += 3) { const [name, f] = checks[i]; if (only && !name.includes(only)) continue; try { await f(); console.log(`✔ ${name}`); } catch (e) { bad++; console.log(`✖ ${name}\n   ${String(e.stack).slice(0, 700)}`); } } }));
await browser.close(); console.log(bad ? `${bad} failed` : "all passed"); process.exit(bad ? 1 : 0);
