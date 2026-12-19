CREATE TABLE notes (
  id   bigserial PRIMARY KEY,
  text text NOT NULL
);

INSERT INTO notes (text) VALUES ('Première note, écrite par la migration');
