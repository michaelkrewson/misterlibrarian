-- m8k.io site-wide search (2026-10-10). Cloudflare D1 database "m8k-search".
-- One row per public page (from every sitemap) + an FTS5 full-text index kept in
-- sync by triggers. Rebuilt incrementally by tools/build_search_index.py.
CREATE TABLE IF NOT EXISTS docs (
  url   TEXT PRIMARY KEY,   -- canonical public URL
  pub   TEXT NOT NULL,      -- bible | ask | ledger | notebook | regimen | abroad | west
  kind  TEXT NOT NULL,      -- chapter | book | answer | post | board | reference | page
  lang  TEXT NOT NULL,      -- en | es
  title TEXT NOT NULL,
  descr TEXT NOT NULL DEFAULT '',
  body  TEXT NOT NULL DEFAULT '',
  date  TEXT NOT NULL DEFAULT '',
  anchor TEXT NOT NULL DEFAULT '',  -- chapters: 'cv' = id="v3-16", 'v' = id="v16", '' = none
  hash  TEXT NOT NULL
);
CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
  title, descr, body,
  content='docs', content_rowid='rowid',
  tokenize='porter unicode61 remove_diacritics 2'
);
CREATE TRIGGER IF NOT EXISTS docs_ai AFTER INSERT ON docs BEGIN
  INSERT INTO docs_fts(rowid, title, descr, body) VALUES (new.rowid, new.title, new.descr, new.body);
END;
CREATE TRIGGER IF NOT EXISTS docs_ad AFTER DELETE ON docs BEGIN
  INSERT INTO docs_fts(docs_fts, rowid, title, descr, body) VALUES ('delete', old.rowid, old.title, old.descr, old.body);
END;
CREATE TRIGGER IF NOT EXISTS docs_au AFTER UPDATE ON docs BEGIN
  INSERT INTO docs_fts(docs_fts, rowid, title, descr, body) VALUES ('delete', old.rowid, old.title, old.descr, old.body);
  INSERT INTO docs_fts(rowid, title, descr, body) VALUES (new.rowid, new.title, new.descr, new.body);
END;

-- Links to Micwyn encyclopedia entries (2026-12-24, Micwyn AR-1615): one row per page and entry, with the sentence the link sits in.
-- Micwyn's "What links here" (/encyclopedia/links/<id>) reads it through its SEARCH binding. Rebuilt with the page's row.
CREATE TABLE IF NOT EXISTS micwyn_links (
  url      TEXT NOT NULL,
  entry_id INTEGER NOT NULL,
  why      TEXT,
  PRIMARY KEY (url, entry_id)
);
CREATE INDEX IF NOT EXISTS micwyn_links_entry ON micwyn_links (entry_id);
