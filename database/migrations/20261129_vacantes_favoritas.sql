-- ============================================================================
-- PARA REVISIÓN ANTES DE DESPLEGAR. No se ha aplicado a producción.
-- RF-031 / HU-55: vacantes favoritas privadas, guardadas en la cuenta del egresado.
-- Aplicar ANTES de publicar el código (rol postgres en Supabase). Es repetible.
-- ============================================================================
BEGIN;

CREATE TABLE IF NOT EXISTS vacantes_favoritas (
    id_egresado UUID NOT NULL REFERENCES egresados(id) ON DELETE CASCADE,
    id_vacante UUID NOT NULL REFERENCES vacantes(id) ON DELETE CASCADE,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (id_egresado, id_vacante)
);

-- Solo la API la usa: nada de acceso directo desde las claves públicas de Supabase.
ALTER TABLE vacantes_favoritas ENABLE ROW LEVEL SECURITY;
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'anon') THEN
        REVOKE ALL ON vacantes_favoritas FROM anon, authenticated;
    END IF;
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vincula_app') THEN
        GRANT SELECT, INSERT, DELETE ON vacantes_favoritas TO vincula_app;
        DROP POLICY IF EXISTS vincula_app_total ON vacantes_favoritas;
        CREATE POLICY vincula_app_total ON vacantes_favoritas FOR ALL TO vincula_app USING (true) WITH CHECK (true);
    END IF;
END $$;

COMMIT;
