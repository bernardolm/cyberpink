CREATE TABLE IF NOT EXISTS character (
    id                   INTEGER PRIMARY KEY,
    name                 TEXT    NOT NULL,
    level                INTEGER NOT NULL,
    street_cred          INTEGER NOT NULL,
    attribute_points     INTEGER NOT NULL,
    perk_points          INTEGER NOT NULL,
    relic_points         INTEGER NOT NULL,
    capacity             INTEGER,
    reset                TEXT    NOT NULL,
    archetype            TEXT,
    weapon_class_1       TEXT,
    weapon_class_2       TEXT,
    recorded_level       INTEGER NOT NULL,
    recorded_street_cred INTEGER NOT NULL,
    updated_at           TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS attribute (
    character_id INTEGER NOT NULL REFERENCES character (id) ON DELETE CASCADE,
    name_en_us   TEXT    NOT NULL,
    name_pt_br   TEXT    NOT NULL,
    value        INTEGER NOT NULL,
    spent_from   INTEGER,
    spent_to     INTEGER,
    PRIMARY KEY (character_id, name_en_us)
);

CREATE TABLE IF NOT EXISTS item (
    character_id INTEGER NOT NULL REFERENCES character (id) ON DELETE CASCADE,
    kind         TEXT    NOT NULL CHECK (kind IN ('perk', 'implant', 'weapon', 'vehicle')),
    name_en_us   TEXT    NOT NULL,
    name_pt_br   TEXT    NOT NULL,
    PRIMARY KEY (character_id, kind, name_en_us)
);
