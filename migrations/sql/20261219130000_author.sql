-- La valeur par défaut laisse la version précédente écrire des notes sans connaître la colonne.
ALTER TABLE notes ADD COLUMN author text NOT NULL DEFAULT 'anonyme';
