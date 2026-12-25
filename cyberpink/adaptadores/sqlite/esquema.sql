CREATE TABLE IF NOT EXISTS personagem (
    id                       INTEGER PRIMARY KEY,
    nome                     TEXT    NOT NULL,
    nivel                    INTEGER NOT NULL,
    credibilidade            INTEGER NOT NULL,
    pontos_de_atributo       INTEGER NOT NULL,
    pontos_de_vantagem       INTEGER NOT NULL,
    pontos_do_relic          INTEGER NOT NULL,
    capacidade               INTEGER,
    reset                    TEXT    NOT NULL,
    estilo                   TEXT,
    nivel_registrado         INTEGER NOT NULL,
    credibilidade_registrada INTEGER NOT NULL,
    atualizado_em            TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS atributo (
    personagem_id INTEGER NOT NULL REFERENCES personagem (id) ON DELETE CASCADE,
    nome          TEXT    NOT NULL,
    valor         INTEGER NOT NULL,
    gasto_de      INTEGER,
    gasto_para    INTEGER,
    PRIMARY KEY (personagem_id, nome)
);

CREATE TABLE IF NOT EXISTS item (
    personagem_id INTEGER NOT NULL REFERENCES personagem (id) ON DELETE CASCADE,
    tipo          TEXT    NOT NULL CHECK (tipo IN ('vantagem', 'implante', 'arma', 'pendencia')),
    nome          TEXT    NOT NULL,
    PRIMARY KEY (personagem_id, tipo, nome)
);
