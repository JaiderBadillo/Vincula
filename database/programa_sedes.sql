-- Un programa puede ofrecerse en varias sedes. programas_academicos.id_sede queda como la primera.
-- Aplicar ANTES de desplegar el backend que usa la tabla.
CREATE TABLE IF NOT EXISTS programa_sedes (
    id_programa UUID NOT NULL REFERENCES programas_academicos(id) ON DELETE CASCADE,
    id_sede UUID NOT NULL REFERENCES sedes_institucion(id) ON DELETE RESTRICT,
    PRIMARY KEY (id_programa, id_sede)
);
ALTER TABLE programa_sedes ENABLE ROW LEVEL SECURITY;

INSERT INTO programa_sedes (id_programa, id_sede)
SELECT id, id_sede FROM programas_academicos WHERE id_sede IS NOT NULL
ON CONFLICT DO NOTHING;
