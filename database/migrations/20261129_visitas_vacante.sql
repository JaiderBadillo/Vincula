-- ============================================================================
-- PARA REVISIÓN ANTES DE DESPLEGAR. No se ha aplicado a producción.
-- RF-019 / HU-22: alcance y visitas de las vacantes. La empresa solo ve totales, nunca quién la vio.
-- Aplicar ANTES de publicar el código (rol postgres en Supabase). Es repetible.
-- ============================================================================
BEGIN;

CREATE TABLE IF NOT EXISTS visitas_vacante (
    id_vacante UUID NOT NULL REFERENCES vacantes(id) ON DELETE CASCADE,
    id_egresado UUID NOT NULL REFERENCES egresados(id) ON DELETE CASCADE,
    veces INTEGER NOT NULL DEFAULT 1,
    primera_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    ultima_en TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (id_vacante, id_egresado)
);

-- Solo la API la usa: nada de acceso directo desde las claves públicas de Supabase.
ALTER TABLE visitas_vacante ENABLE ROW LEVEL SECURITY;
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'anon') THEN
        REVOKE ALL ON visitas_vacante FROM anon, authenticated;
    END IF;
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'vincula_app') THEN
        GRANT SELECT, INSERT, UPDATE ON visitas_vacante TO vincula_app;
        DROP POLICY IF EXISTS vincula_app_total ON visitas_vacante;
        CREATE POLICY vincula_app_total ON visitas_vacante FOR ALL TO vincula_app USING (true) WITH CHECK (true);
    END IF;
END $$;

COMMIT;
