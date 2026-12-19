CREATE TABLE tags (name text);
ALTER TABLE notes ADD CONSTRAINT notes_text_unique UNIQUE (text);
