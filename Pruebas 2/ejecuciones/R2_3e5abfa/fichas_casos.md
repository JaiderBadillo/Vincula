# Fichas de casos

Las rutas y el método identificado permiten reproducir cada aserción. Los pasos para preparar y restaurar el entorno están en LEEME.md.

## CP-PRIV-001 · account settings come from authenticated user

- Objetivo y requisito: OE6 / RF-035.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_account_settings.AccountSettingsTests.test_account_settings_come_from_authenticated_user.
- Resultado esperado: Aserciones del caso test_account_settings.AccountSettingsTests.test_account_settings_come_from_authenticated_user.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PRIV-002 · delete my account requires confirmation and never deletes the user row

- Objetivo y requisito: OE6 / RF-035.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_account_settings.AccountSettingsTests.test_delete_my_account_requires_confirmation_and_never_deletes_the_user_row.
- Resultado esperado: Aserciones del caso test_account_settings.AccountSettingsTests.test_delete_my_account_requires_confirmation_and_never_deletes_the_user_row.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PRIV-003 · get my personal data returns categories and purposes

- Objetivo y requisito: OE6 / RF-035.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_account_settings.AccountSettingsTests.test_get_my_personal_data_returns_categories_and_purposes.
- Resultado esperado: Aserciones del caso test_account_settings.AccountSettingsTests.test_get_my_personal_data_returns_categories_and_purposes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-001 · google login links google sub for graduate

- Objetivo y requisito: OE6 / RF-003.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_account_settings.AccountSettingsTests.test_google_login_links_google_sub_for_graduate.
- Resultado esperado: Aserciones del caso test_account_settings.AccountSettingsTests.test_google_login_links_google_sub_for_graduate.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-002 · password change requires current password for company admin

- Objetivo y requisito: OE6 / RF-002.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_account_settings.AccountSettingsTests.test_password_change_requires_current_password_for_company_admin.
- Resultado esperado: Aserciones del caso test_account_settings.AccountSettingsTests.test_password_change_requires_current_password_for_company_admin.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-001 · persists extra only for authenticated owner

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.AdditionalProfileTests.test_persists_extra_only_for_authenticated_owner.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.AdditionalProfileTests.test_persists_extra_only_for_authenticated_owner.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-002 · rejects unknown fields and oversized images

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.AdditionalProfileTests.test_rejects_unknown_fields_and_oversized_images.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.AdditionalProfileTests.test_rejects_unknown_fields_and_oversized_images.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-003 · an old invalid item already stored does not block other changes

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.ExperienceDatesTests.test_an_old_invalid_item_already_stored_does_not_block_other_changes.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.ExperienceDatesTests.test_an_old_invalid_item_already_stored_does_not_block_other_changes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-004 · end before start is rejected and nothing changes

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.ExperienceDatesTests.test_end_before_start_is_rejected_and_nothing_changes.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.ExperienceDatesTests.test_end_before_start_is_rejected_and_nothing_changes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-005 · missing or malformed dates are rejected

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.ExperienceDatesTests.test_missing_or_malformed_dates_are_rejected.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.ExperienceDatesTests.test_missing_or_malformed_dates_are_rejected.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-006 · valid current and same month are saved

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_additional_graduate_profile.ExperienceDatesTests.test_valid_current_and_same_month_are_saved.
- Resultado esperado: Aserciones del caso test_additional_graduate_profile.ExperienceDatesTests.test_valid_current_and_same_month_are_saved.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-SEG-001 · institution admin account cannot be suspended or unlinked

- Objetivo y requisito: OE6 / RF-023.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_advisor_access.AdvisorAccessTests.test_institution_admin_account_cannot_be_suspended_or_unlinked.
- Resultado esperado: Aserciones del caso test_advisor_access.AdvisorAccessTests.test_institution_admin_account_cannot_be_suspended_or_unlinked.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-SEG-002 · unlink cuts open sessions and reactivation restores them

- Objetivo y requisito: OE6 / RF-023.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_advisor_access.AdvisorAccessTests.test_unlink_cuts_open_sessions_and_reactivation_restores_them.
- Resultado esperado: Aserciones del caso test_advisor_access.AdvisorAccessTests.test_unlink_cuts_open_sessions_and_reactivation_restores_them.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-001 · enlaces solo http y sin datos no inventa

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_enlaces_solo_http_y_sin_datos_no_inventa.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_enlaces_solo_http_y_sin_datos_no_inventa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-002 · experiencia del perfil adicional

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_experiencia_del_perfil_adicional.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_experiencia_del_perfil_adicional.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-003 · marca que pide la vacante y que tiene el candidato

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_marca_que_pide_la_vacante_y_que_tiene_el_candidato.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_marca_que_pide_la_vacante_y_que_tiene_el_candidato.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-004 · oferta confidencial no se revela

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_oferta_confidencial_no_se_revela.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_oferta_confidencial_no_se_revela.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-005 · respeta que el egresado no comparta su aspiracion

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_respeta_que_el_egresado_no_comparta_su_aspiracion.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_respeta_que_el_egresado_no_comparta_su_aspiracion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-006 · salario compatible o que supera la oferta

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_salario_compatible_o_que_supera_la_oferta.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_salario_compatible_o_que_supera_la_oferta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-007 · une habilidades de tablas y perfil adicional sin duplicar

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.BuildProfileTests.test_une_habilidades_de_tablas_y_perfil_adicional_sin_duplicar.
- Resultado esperado: Aserciones del caso test_candidate_profile.BuildProfileTests.test_une_habilidades_de_tablas_y_perfil_adicional_sin_duplicar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-008 · hoja de vida con ids invalidos da 404

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.ScopeTests.test_hoja_de_vida_con_ids_invalidos_da_404.
- Resultado esperado: Aserciones del caso test_candidate_profile.ScopeTests.test_hoja_de_vida_con_ids_invalidos_da_404.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-009 · ids invalidos dan 404 sin consultar

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_candidate_profile.ScopeTests.test_ids_invalidos_dan_404_sin_consultar.
- Resultado esperado: Aserciones del caso test_candidate_profile.ScopeTests.test_ids_invalidos_dan_404_sin_consultar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-SEG-003 · cuenta fases contrataciones y origen

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_activity.CompanyActivityTest.test_cuenta_fases_contrataciones_y_origen.
- Resultado esperado: Aserciones del caso test_company_activity.CompanyActivityTest.test_cuenta_fases_contrataciones_y_origen.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-SEG-004 · sin registros no se inventa nada

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_activity.CompanyActivityTest.test_sin_registros_no_se_inventa_nada.
- Resultado esperado: Aserciones del caso test_company_activity.CompanyActivityTest.test_sin_registros_no_se_inventa_nada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-001 · data uri becomes versioned link

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_media.CompanyMediaTest.test_data_uri_becomes_versioned_link.
- Resultado esperado: Aserciones del caso test_company_media.CompanyMediaTest.test_data_uri_becomes_versioned_link.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-002 · decode image

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_media.CompanyMediaTest.test_decode_image.
- Resultado esperado: Aserciones del caso test_company_media.CompanyMediaTest.test_decode_image.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-003 · https and empty values are kept

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_media.CompanyMediaTest.test_https_and_empty_values_are_kept.
- Resultado esperado: Aserciones del caso test_company_media.CompanyMediaTest.test_https_and_empty_values_are_kept.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-004 · company is resolved from token

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_profile.CompanyProfileTests.test_company_is_resolved_from_token.
- Resultado esperado: Aserciones del caso test_company_profile.CompanyProfileTests.test_company_is_resolved_from_token.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-005 · invalid image rejected

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_profile.CompanyProfileTests.test_invalid_image_rejected.
- Resultado esperado: Aserciones del caso test_company_profile.CompanyProfileTests.test_invalid_image_rejected.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-006 · reads real company and saves editable fields

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_profile.CompanyProfileTests.test_reads_real_company_and_saves_editable_fields.
- Resultado esperado: Aserciones del caso test_company_profile.CompanyProfileTests.test_reads_real_company_and_saves_editable_fields.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-007 · verified legal identity cannot change

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_profile.CompanyProfileTests.test_verified_legal_identity_cannot_change.
- Resultado esperado: Aserciones del caso test_company_profile.CompanyProfileTests.test_verified_legal_identity_cannot_change.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-008 · admin login displays company recruiter displays person

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_recruiters.RecruiterTests.test_admin_login_displays_company_recruiter_displays_person.
- Resultado esperado: Aserciones del caso test_company_recruiters.RecruiterTests.test_admin_login_displays_company_recruiter_displays_person.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-009 · company list filters admin and default password rejected

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_recruiters.RecruiterTests.test_company_list_filters_admin_and_default_password_rejected.
- Resultado esperado: Aserciones del caso test_company_recruiters.RecruiterTests.test_company_list_filters_admin_and_default_password_rejected.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-010 · legacy shared password cannot log in

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_company_recruiters.RecruiterTests.test_legacy_shared_password_cannot_log_in.
- Resultado esperado: Aserciones del caso test_company_recruiters.RecruiterTests.test_legacy_shared_password_cannot_log_in.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PRIV-004 · only the none option hides contact

- Objetivo y requisito: OE6 / RF-035.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_contact_privacy.ContactPrivacyTests.test_only_the_none_option_hides_contact.
- Resultado esperado: Aserciones del caso test_contact_privacy.ContactPrivacyTests.test_only_the_none_option_hides_contact.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-001 · empresa ve instituciones con programas y filtra por programa

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.BuscarContrapartesTests.test_empresa_ve_instituciones_con_programas_y_filtra_por_programa.
- Resultado esperado: Aserciones del caso test_convenios.BuscarContrapartesTests.test_empresa_ve_instituciones_con_programas_y_filtra_por_programa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-002 · filtros reales segun el lado

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.BuscarContrapartesTests.test_filtros_reales_segun_el_lado.
- Resultado esperado: Aserciones del caso test_convenios.BuscarContrapartesTests.test_filtros_reales_segun_el_lado.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-003 · ies ve empresas con vacantes y su relacion

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.BuscarContrapartesTests.test_ies_ve_empresas_con_vacantes_y_su_relacion.
- Resultado esperado: Aserciones del caso test_convenios.BuscarContrapartesTests.test_ies_ve_empresas_con_vacantes_y_su_relacion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-004 · condiciones son opcionales

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.CondicionesTests.test_condiciones_son_opcionales.
- Resultado esperado: Aserciones del caso test_convenios.CondicionesTests.test_condiciones_son_opcionales.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-005 · guarda las condiciones sin repetir compromisos

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.CondicionesTests.test_guarda_las_condiciones_sin_repetir_compromisos.
- Resultado esperado: Aserciones del caso test_convenios.CondicionesTests.test_guarda_las_condiciones_sin_repetir_compromisos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-006 · valores fuera de la lista se rechazan

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.CondicionesTests.test_valores_fuera_de_la_lista_se_rechazan.
- Resultado esperado: Aserciones del caso test_convenios.CondicionesTests.test_valores_fuera_de_la_lista_se_rechazan.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-007 · ambas partes deben estar aprobadas

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ProponerTests.test_ambas_partes_deben_estar_aprobadas.
- Resultado esperado: Aserciones del caso test_convenios.ProponerTests.test_ambas_partes_deben_estar_aprobadas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-008 · nombre obligatorio y varios convenios con nombres distintos

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ProponerTests.test_nombre_obligatorio_y_varios_convenios_con_nombres_distintos.
- Resultado esperado: Aserciones del caso test_convenios.ProponerTests.test_nombre_obligatorio_y_varios_convenios_con_nombres_distintos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-009 · propone y avisa a la otra parte

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ProponerTests.test_propone_y_avisa_a_la_otra_parte.
- Resultado esperado: Aserciones del caso test_convenios.ProponerTests.test_propone_y_avisa_a_la_otra_parte.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-010 · tipo invalido

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ProponerTests.test_tipo_invalido.
- Resultado esperado: Aserciones del caso test_convenios.ProponerTests.test_tipo_invalido.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-011 · aceptar crea el convenio y avisa a quien propuso

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_aceptar_crea_el_convenio_y_avisa_a_quien_propuso.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_aceptar_crea_el_convenio_y_avisa_a_quien_propuso.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-012 · propuesta ajena o inexistente es 404

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_propuesta_ajena_o_inexistente_es_404.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_propuesta_ajena_o_inexistente_es_404.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-013 · quien propuso no puede aceptar su propia propuesta

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_quien_propuso_no_puede_aceptar_su_propia_propuesta.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_quien_propuso_no_puede_aceptar_su_propia_propuesta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-014 · quien recibe no puede retirar

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_quien_recibe_no_puede_retirar.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_quien_recibe_no_puede_retirar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-015 · rechazar exige motivo

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_rechazar_exige_motivo.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_rechazar_exige_motivo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-016 · retirar la propia propuesta no crea convenio ni avisa

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_retirar_la_propia_propuesta_no_crea_convenio_ni_avisa.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_retirar_la_propia_propuesta_no_crea_convenio_ni_avisa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-017 · ya resuelta es 409

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.ResponderTests.test_ya_resuelta_es_409.
- Resultado esperado: Aserciones del caso test_convenios.ResponderTests.test_ya_resuelta_es_409.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-018 · lado segun el rol

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.SideTests.test_lado_segun_el_rol.
- Resultado esperado: Aserciones del caso test_convenios.SideTests.test_lado_segun_el_rol.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-019 · responde quien no propuso

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.SideTests.test_responde_quien_no_propuso.
- Resultado esperado: Aserciones del caso test_convenios.SideTests.test_responde_quien_no_propuso.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-020 · sin entidad o con otro rol se rechaza

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.SideTests.test_sin_entidad_o_con_otro_rol_se_rechaza.
- Resultado esperado: Aserciones del caso test_convenios.SideTests.test_sin_entidad_o_con_otro_rol_se_rechaza.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-021 · convenio de otra empresa o vencido no sirve

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.VacanteExclusivaTests.test_convenio_de_otra_empresa_o_vencido_no_sirve.
- Resultado esperado: Aserciones del caso test_convenios.VacanteExclusivaTests.test_convenio_de_otra_empresa_o_vencido_no_sirve.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-022 · convenio vigente de la empresa se acepta

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.VacanteExclusivaTests.test_convenio_vigente_de_la_empresa_se_acepta.
- Resultado esperado: Aserciones del caso test_convenios.VacanteExclusivaTests.test_convenio_vigente_de_la_empresa_se_acepta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-023 · egresado ve ademas las de su ies con convenio vigente

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.VacanteExclusivaTests.test_egresado_ve_ademas_las_de_su_ies_con_convenio_vigente.
- Resultado esperado: Aserciones del caso test_convenios.VacanteExclusivaTests.test_egresado_ve_ademas_las_de_su_ies_con_convenio_vigente.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-024 · visitante solo ve las abiertas a todos

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_convenios.VacanteExclusivaTests.test_visitante_solo_ve_las_abiertas_a_todos.
- Resultado esperado: Aserciones del caso test_convenios.VacanteExclusivaTests.test_visitante_solo_ve_las_abiertas_a_todos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-001 · el coseno se reescala con los limites calibrados

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.AffinityScaleTests.test_el_coseno_se_reescala_con_los_limites_calibrados.
- Resultado esperado: Aserciones del caso test_copilot_resilience.AffinityScaleTests.test_el_coseno_se_reescala_con_los_limites_calibrados.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-002 · fallos espaciados no abren

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.BreakerTests.test_fallos_espaciados_no_abren.
- Resultado esperado: Aserciones del caso test_copilot_resilience.BreakerTests.test_fallos_espaciados_no_abren.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-003 · tres fallos en 30 s abren y una prueba recupera

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.BreakerTests.test_tres_fallos_en_30_s_abren_y_una_prueba_recupera.
- Resultado esperado: Aserciones del caso test_copilot_resilience.BreakerTests.test_tres_fallos_en_30_s_abren_y_una_prueba_recupera.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-004 · distingue recuperado de citado y anula citas inventadas

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.CitationTests.test_distingue_recuperado_de_citado_y_anula_citas_inventadas.
- Resultado esperado: Aserciones del caso test_copilot_resilience.CitationTests.test_distingue_recuperado_de_citado_y_anula_citas_inventadas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-005 · identificadores estables con procedencia version y permiso

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.CitationTests.test_identificadores_estables_con_procedencia_version_y_permiso.
- Resultado esperado: Aserciones del caso test_copilot_resilience.CitationTests.test_identificadores_estables_con_procedencia_version_y_permiso.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-006 · 429 error de servicio y vacia

- Objetivo y requisito: OE6 / RNF-012 RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_429_error_de_servicio_y_vacia.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_429_error_de_servicio_y_vacia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-007 · conserva el contexto por turnos

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_conserva_el_contexto_por_turnos.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_conserva_el_contexto_por_turnos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-008 · el presupuesto nunca supera 45 segundos

- Objetivo y requisito: OE6 / RNF-012 RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_el_presupuesto_nunca_supera_45_segundos.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_el_presupuesto_nunca_supera_45_segundos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-009 · proveedor lento respeta el presupuesto total y cancela

- Objetivo y requisito: OE6 / RNF-012 RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_proveedor_lento_respeta_el_presupuesto_total_y_cancela.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_proveedor_lento_respeta_el_presupuesto_total_y_cancela.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-010 · reintentos dentro del mismo presupuesto

- Objetivo y requisito: OE6 / RNF-012 RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_reintentos_dentro_del_mismo_presupuesto.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_reintentos_dentro_del_mismo_presupuesto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-011 · respuesta con fuentes recuperadas y citadas

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_respuesta_con_fuentes_recuperadas_y_citadas.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_respuesta_con_fuentes_recuperadas_y_citadas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-012 · respuesta sin citas se marca sin evidencia

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_respuesta_sin_citas_se_marca_sin_evidencia.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_respuesta_sin_citas_se_marca_sin_evidencia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RES-013 · tres fallos degradan sin llamar al proveedor y luego recupera

- Objetivo y requisito: OE6 / RNF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_copilot_resilience.EndpointTests.test_tres_fallos_degradan_sin_llamar_al_proveedor_y_luego_recupera.
- Resultado esperado: Aserciones del caso test_copilot_resilience.EndpointTests.test_tres_fallos_degradan_sin_llamar_al_proveedor_y_luego_recupera.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-001 · herramienta declarada convierte afin en directa

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_herramienta_declarada_convierte_afin_en_directa.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_herramienta_declarada_convierte_afin_en_directa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-002 · indice pondera obligatoria y cobertura

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_indice_pondera_obligatoria_y_cobertura.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_indice_pondera_obligatoria_y_cobertura.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-003 · sin malla no hay indice aunque haya vacantes

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_sin_malla_no_hay_indice_aunque_haya_vacantes.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_sin_malla_no_hay_indice_aunque_haya_vacantes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-004 · sin vacantes no inventa demanda ni indice

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_sin_vacantes_no_inventa_demanda_ni_indice.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_sin_vacantes_no_inventa_demanda_ni_indice.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-005 · solo cuentan vacantes dirigidas al programa

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_solo_cuentan_vacantes_dirigidas_al_programa.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_solo_cuentan_vacantes_dirigidas_al_programa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-006 · taxonomia por palabra completa

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_taxonomia_por_palabra_completa.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_taxonomia_por_palabra_completa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-007 · vacante sin competencias usa terminos de su texto

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PertinenceAlgorithmTests.test_vacante_sin_competencias_usa_terminos_de_su_texto.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PertinenceAlgorithmTests.test_vacante_sin_competencias_usa_terminos_de_su_texto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-008 · programa de otra ies responde 404

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.ProgramAccessTests.test_programa_de_otra_ies_responde_404.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.ProgramAccessTests.test_programa_de_otra_ies_responde_404.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-009 · capa semantica cubre redacciones fuera de la taxonomia

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PropaedeuticCycleTests.test_capa_semantica_cubre_redacciones_fuera_de_la_taxonomia.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PropaedeuticCycleTests.test_capa_semantica_cubre_redacciones_fuera_de_la_taxonomia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-010 · capa semantica no aplica a competencias blandas

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PropaedeuticCycleTests.test_capa_semantica_no_aplica_a_competencias_blandas.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PropaedeuticCycleTests.test_capa_semantica_no_aplica_a_competencias_blandas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-011 · la malla del ciclo previo cuenta y se identifica

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PropaedeuticCycleTests.test_la_malla_del_ciclo_previo_cuenta_y_se_identifica.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PropaedeuticCycleTests.test_la_malla_del_ciclo_previo_cuenta_y_se_identifica.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-012 · los semestres propios continuan tras el ciclo previo

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PropaedeuticCycleTests.test_los_semestres_propios_continuan_tras_el_ciclo_previo.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PropaedeuticCycleTests.test_los_semestres_propios_continuan_tras_el_ciclo_previo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-013 · sin malla propia no esta registrada aunque el previo tenga

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.PropaedeuticCycleTests.test_sin_malla_propia_no_esta_registrada_aunque_el_previo_tenga.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.PropaedeuticCycleTests.test_sin_malla_propia_no_esta_registrada_aunque_el_previo_tenga.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-014 · materias de software y datos tienen area

- Objetivo y requisito: OE5 OE6 / RF-041.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_curriculum_traceability.SoftwareSubjectsTests.test_materias_de_software_y_datos_tienen_area.
- Resultado esperado: Aserciones del caso test_curriculum_traceability.SoftwareSubjectsTests.test_materias_de_software_y_datos_tienen_area.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-ARCH-001 · habilidades idiomas y enlaces con evidencia

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_analysis.AnalisisHojaDeVida.test_habilidades_idiomas_y_enlaces_con_evidencia.
- Resultado esperado: Aserciones del caso test_cv_analysis.AnalisisHojaDeVida.test_habilidades_idiomas_y_enlaces_con_evidencia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-ARCH-002 · texto sin datos reconocibles

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_analysis.AnalisisHojaDeVida.test_texto_sin_datos_reconocibles.
- Resultado esperado: Aserciones del caso test_cv_analysis.AnalisisHojaDeVida.test_texto_sin_datos_reconocibles.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-011 · formatos

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_sections.RangosDeFechas.test_formatos.
- Resultado esperado: Aserciones del caso test_cv_sections.RangosDeFechas.test_formatos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-012 · lo que no es rango

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_sections.RangosDeFechas.test_lo_que_no_es_rango.
- Resultado esperado: Aserciones del caso test_cv_sections.RangosDeFechas.test_lo_que_no_es_rango.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-013 · experiencia

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_sections.Secciones.test_experiencia.
- Resultado esperado: Aserciones del caso test_cv_sections.Secciones.test_experiencia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-014 · habilidades listadas y referencias fuera

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_sections.Secciones.test_habilidades_listadas_y_referencias_fuera.
- Resultado esperado: Aserciones del caso test_cv_sections.Secciones.test_habilidades_listadas_y_referencias_fuera.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-015 · sin secciones no adivina

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_cv_sections.Secciones.test_sin_secciones_no_adivina.
- Resultado esperado: Aserciones del caso test_cv_sections.Secciones.test_sin_secciones_no_adivina.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-025 · company only offers documents marked for correction

- Objetivo y requisito: OE6 / RF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_corrections.DocumentCorrectionTests.test_company_only_offers_documents_marked_for_correction.
- Resultado esperado: Aserciones del caso test_document_corrections.DocumentCorrectionTests.test_company_only_offers_documents_marked_for_correction.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-026 · rejected graduate sees reason and can upload without existing diploma

- Objetivo y requisito: OE6 / RF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_corrections.DocumentCorrectionTests.test_rejected_graduate_sees_reason_and_can_upload_without_existing_diploma.
- Resultado esperado: Aserciones del caso test_document_corrections.DocumentCorrectionTests.test_rejected_graduate_sees_reason_and_can_upload_without_existing_diploma.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-007 · existing company url without user upload is not signed

- Objetivo y requisito: OE6 / RF-025.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_provenance.DocumentProvenanceTests.test_existing_company_url_without_user_upload_is_not_signed.
- Resultado esperado: Aserciones del caso test_document_provenance.DocumentProvenanceTests.test_existing_company_url_without_user_upload_is_not_signed.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-008 · existing storage url without graduate upload is not viewable

- Objetivo y requisito: OE6 / RF-025.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_provenance.DocumentProvenanceTests.test_existing_storage_url_without_graduate_upload_is_not_viewable.
- Resultado esperado: Aserciones del caso test_document_provenance.DocumentProvenanceTests.test_existing_storage_url_without_graduate_upload_is_not_viewable.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-009 · graduate profile exposes real verification and academic metadata

- Objetivo y requisito: OE6 / RF-025.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_provenance.DocumentProvenanceTests.test_graduate_profile_exposes_real_verification_and_academic_metadata.
- Resultado esperado: Aserciones del caso test_document_provenance.DocumentProvenanceTests.test_graduate_profile_exposes_real_verification_and_academic_metadata.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-010 · graduate profile uses record and does not claim verification

- Objetivo y requisito: OE6 / RF-025.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_provenance.DocumentProvenanceTests.test_graduate_profile_uses_record_and_does_not_claim_verification.
- Resultado esperado: Aserciones del caso test_document_provenance.DocumentProvenanceTests.test_graduate_profile_uses_record_and_does_not_claim_verification.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-ARCH-003 · invalid pdf cannot be stored as a document

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_storage.DocumentStorageTests.test_invalid_pdf_cannot_be_stored_as_a_document.
- Resultado esperado: Aserciones del caso test_document_storage.DocumentStorageTests.test_invalid_pdf_cannot_be_stored_as_a_document.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-ARCH-004 · missing storage never returns a mock document

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_document_storage.DocumentStorageTests.test_missing_storage_never_returns_a_mock_document.
- Resultado esperado: Aserciones del caso test_document_storage.DocumentStorageTests.test_missing_storage_never_returns_a_mock_document.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-MATCH-001 · incluye experiencia y omite datos personales

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_embedding_text.ProfileTextTest.test_incluye_experiencia_y_omite_datos_personales.
- Resultado esperado: Aserciones del caso test_embedding_text.ProfileTextTest.test_incluye_experiencia_y_omite_datos_personales.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-MATCH-002 · sin experiencia no falla

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_embedding_text.ProfileTextTest.test_sin_experiencia_no_falla.
- Resultado esperado: Aserciones del caso test_embedding_text.ProfileTextTest.test_sin_experiencia_no_falla.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-001 · authentication required for both routes

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_authentication_required_for_both_routes.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_authentication_required_for_both_routes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-002 · invalid documents

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_invalid_documents.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_invalid_documents.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-003 · missing key is explicit

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_missing_key_is_explicit.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_missing_key_is_explicit.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-004 · other roles cannot chat or read documents

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_other_roles_cannot_chat_or_read_documents.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_other_roles_cannot_chat_or_read_documents.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-005 · payload limits and history roles

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_payload_limits_and_history_roles.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_payload_limits_and_history_roles.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-006 · real text extraction

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateChatTests.test_real_text_extraction.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateChatTests.test_real_text_extraction.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-007 · retrieve graduate profile includes career and skills without pii

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.GraduateProfileRetrievalTests.test_retrieve_graduate_profile_includes_career_and_skills_without_pii.
- Resultado esperado: Aserciones del caso test_graduate_chat.GraduateProfileRetrievalTests.test_retrieve_graduate_profile_includes_career_and_skills_without_pii.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-008 · profile cv endpoint reads owned pdf

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProfileCvChatTests.test_profile_cv_endpoint_reads_owned_pdf.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProfileCvChatTests.test_profile_cv_endpoint_reads_owned_pdf.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-009 · profile cv endpoint returns 404 when not found or not owned

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProfileCvChatTests.test_profile_cv_endpoint_returns_404_when_not_found_or_not_owned.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProfileCvChatTests.test_profile_cv_endpoint_returns_404_when_not_found_or_not_owned.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-010 · diagnostic hint never contains provider or user text

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_diagnostic_hint_never_contains_provider_or_user_text.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_diagnostic_hint_never_contains_provider_or_user_text.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-011 · empty blocked and timeout responses

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_empty_blocked_and_timeout_responses.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_empty_blocked_and_timeout_responses.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-012 · history document and private key transport

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_history_document_and_private_key_transport.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_history_document_and_private_key_transport.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-013 · provider failures do not leak details

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_provider_failures_do_not_leak_details.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_provider_failures_do_not_leak_details.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-014 · rejected api key reports configuration error without leaking key

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_rejected_api_key_reports_configuration_error_without_leaking_key.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_rejected_api_key_reports_configuration_error_without_leaking_key.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-015 · retrieval selects relevant guide and user cv only

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_retrieval_selects_relevant_guide_and_user_cv_only.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_retrieval_selects_relevant_guide_and_user_cv_only.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-016 · slow primary uses faster model with minimal thinking

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.ProviderTests.test_slow_primary_uses_faster_model_with_minimal_thinking.
- Resultado esperado: Aserciones del caso test_graduate_chat.ProviderTests.test_slow_primary_uses_faster_model_with_minimal_thinking.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-017 · consulta ajena no arrastra vacantes

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.VacancyRetrievalTests.test_consulta_ajena_no_arrastra_vacantes.
- Resultado esperado: Aserciones del caso test_graduate_chat.VacancyRetrievalTests.test_consulta_ajena_no_arrastra_vacantes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-018 · corpus tiene guias sustantivas

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.VacancyRetrievalTests.test_corpus_tiene_guias_sustantivas.
- Resultado esperado: Aserciones del caso test_graduate_chat.VacancyRetrievalTests.test_corpus_tiene_guias_sustantivas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-019 · la consulta recupera la vacante pertinente

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.VacancyRetrievalTests.test_la_consulta_recupera_la_vacante_pertinente.
- Resultado esperado: Aserciones del caso test_graduate_chat.VacancyRetrievalTests.test_la_consulta_recupera_la_vacante_pertinente.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-020 · modo entrevista generico recupera vacantes afines como contexto

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.VacancyRetrievalTests.test_modo_entrevista_generico_recupera_vacantes_afines_como_contexto.
- Resultado esperado: Aserciones del caso test_graduate_chat.VacancyRetrievalTests.test_modo_entrevista_generico_recupera_vacantes_afines_como_contexto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-021 · system prompt exige contexto de empresa y carrera en entrevista

- Objetivo y requisito: OE4 OE6 / RF-037.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_chat.VacancyRetrievalTests.test_system_prompt_exige_contexto_de_empresa_y_carrera_en_entrevista.
- Resultado esperado: Aserciones del caso test_graduate_chat.VacancyRetrievalTests.test_system_prompt_exige_contexto_de_empresa_y_carrera_en_entrevista.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-022 · confirmada futura cuenta y gana a una pasada

- Objetivo y requisito: OE4 OE6 / RF-039.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_interview.InterviewToShowTest.test_confirmada_futura_cuenta_y_gana_a_una_pasada.
- Resultado esperado: Aserciones del caso test_graduate_interview.InterviewToShowTest.test_confirmada_futura_cuenta_y_gana_a_una_pasada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-RAG-023 · pasada o por reprogramar no es proxima

- Objetivo y requisito: OE4 OE6 / RF-039.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_interview.InterviewToShowTest.test_pasada_o_por_reprogramar_no_es_proxima.
- Resultado esperado: Aserciones del caso test_graduate_interview.InterviewToShowTest.test_pasada_o_por_reprogramar_no_es_proxima.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-011 · invalid cv cannot be presented as uploaded

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_real_profile.GraduateRealProfileTests.test_invalid_cv_cannot_be_presented_as_uploaded.
- Resultado esperado: Aserciones del caso test_graduate_real_profile.GraduateRealProfileTests.test_invalid_cv_cannot_be_presented_as_uploaded.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-012 · private cv receives short lived signed url

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_real_profile.GraduateRealProfileTests.test_private_cv_receives_short_lived_signed_url.
- Resultado esperado: Aserciones del caso test_graduate_real_profile.GraduateRealProfileTests.test_private_cv_receives_short_lived_signed_url.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PERF-013 · profile returns only stored cv and real person

- Objetivo y requisito: OE6 / RF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_graduate_real_profile.GraduateRealProfileTests.test_profile_returns_only_stored_cv_and_real_person.
- Resultado esperado: Aserciones del caso test_graduate_real_profile.GraduateRealProfileTests.test_profile_returns_only_stored_cv_and_real_person.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-010 · contratado es una fase propia y no una oferta

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_hiring_phase.HiringPhaseTests.test_contratado_es_una_fase_propia_y_no_una_oferta.
- Resultado esperado: Aserciones del caso test_hiring_phase.HiringPhaseTests.test_contratado_es_una_fase_propia_y_no_una_oferta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-011 · descartar sin motivo se rechaza

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_hiring_phase.HiringPhaseTests.test_descartar_sin_motivo_se_rechaza.
- Resultado esperado: Aserciones del caso test_hiring_phase.HiringPhaseTests.test_descartar_sin_motivo_se_rechaza.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-012 · la contratacion se atribuye al programa afin

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_hiring_phase.HiringPhaseTests.test_la_contratacion_se_atribuye_al_programa_afin.
- Resultado esperado: Aserciones del caso test_hiring_phase.HiringPhaseTests.test_la_contratacion_se_atribuye_al_programa_afin.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-POST-013 · sin registro academico no se inventa vinculacion

- Objetivo y requisito: OE6 / RF-012.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_hiring_phase.HiringPhaseTests.test_sin_registro_academico_no_se_inventa_vinculacion.
- Resultado esperado: Aserciones del caso test_hiring_phase.HiringPhaseTests.test_sin_registro_academico_no_se_inventa_vinculacion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-016 · real institution and persistent update

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institution_profile.InstitutionProfileTests.test_real_institution_and_persistent_update.
- Resultado esperado: Aserciones del caso test_institution_profile.InstitutionProfileTests.test_real_institution_and_persistent_update.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-017 · verified identity is immutable

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institution_profile.InstitutionProfileTests.test_verified_identity_is_immutable.
- Resultado esperado: Aserciones del caso test_institution_profile.InstitutionProfileTests.test_verified_identity_is_immutable.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-027 · delete facultad refused when programs exist

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_delete_facultad_refused_when_programs_exist.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_delete_facultad_refused_when_programs_exist.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-028 · delete facultad succeeds without programs

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_delete_facultad_succeeds_without_programs.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_delete_facultad_succeeds_without_programs.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-029 · delete sede refused when programs exist

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_delete_sede_refused_when_programs_exist.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_delete_sede_refused_when_programs_exist.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-030 · program sites must all belong to the institution

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_program_sites_must_all_belong_to_the_institution.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_program_sites_must_all_belong_to_the_institution.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-031 · update facultad updates fields

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_update_facultad_updates_fields.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_update_facultad_updates_fields.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-032 · update programa rejects foreign faculty

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_update_programa_rejects_foreign_faculty.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_update_programa_rejects_foreign_faculty.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-033 · update sede unsets previous main

- Objetivo y requisito: OE6 / RF-042.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_institutions_structure.InstitutionStructureServiceTests.test_update_sede_unsets_previous_main.
- Resultado esperado: Aserciones del caso test_institutions_structure.InstitutionStructureServiceTests.test_update_sede_unsets_previous_main.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-018 · aviso al reclutador

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.EmailTests.test_aviso_al_reclutador.
- Resultado esperado: Aserciones del caso test_interview_response.EmailTests.test_aviso_al_reclutador.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-019 · el correo trae el boton de confirmar y el enlace en texto

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.EmailTests.test_el_correo_trae_el_boton_de_confirmar_y_el_enlace_en_texto.
- Resultado esperado: Aserciones del caso test_interview_response.EmailTests.test_el_correo_trae_el_boton_de_confirmar_y_el_enlace_en_texto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-020 · solo se acepta el enlace de confirmacion de vincula

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.EmailTests.test_solo_se_acepta_el_enlace_de_confirmacion_de_vincula.
- Resultado esperado: Aserciones del caso test_interview_response.EmailTests.test_solo_se_acepta_el_enlace_de_confirmacion_de_vincula.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-021 · confirmar cambia el estado y avisa al reclutador

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.RespondTests.test_confirmar_cambia_el_estado_y_avisa_al_reclutador.
- Resultado esperado: Aserciones del caso test_interview_response.RespondTests.test_confirmar_cambia_el_estado_y_avisa_al_reclutador.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-022 · no se responde una entrevista cancelada ni pasada

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.RespondTests.test_no_se_responde_una_entrevista_cancelada_ni_pasada.
- Resultado esperado: Aserciones del caso test_interview_response.RespondTests.test_no_se_responde_una_entrevista_cancelada_ni_pasada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-023 · pedir otra fecha queda como reprogramada con motivo

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.RespondTests.test_pedir_otra_fecha_queda_como_reprogramada_con_motivo.
- Resultado esperado: Aserciones del caso test_interview_response.RespondTests.test_pedir_otra_fecha_queda_como_reprogramada_con_motivo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-024 · repetir la respuesta no avisa dos veces

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.RespondTests.test_repetir_la_respuesta_no_avisa_dos_veces.
- Resultado esperado: Aserciones del caso test_interview_response.RespondTests.test_repetir_la_respuesta_no_avisa_dos_veces.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-025 · si falla el correo la respuesta se guarda

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.RespondTests.test_si_falla_el_correo_la_respuesta_se_guarda.
- Resultado esperado: Aserciones del caso test_interview_response.RespondTests.test_si_falla_el_correo_la_respuesta_se_guarda.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-026 · token invalido o de sesion se rechaza

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.TokenTests.test_token_invalido_o_de_sesion_se_rechaza.
- Resultado esperado: Aserciones del caso test_interview_response.TokenTests.test_token_invalido_o_de_sesion_se_rechaza.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-027 · token vencido se rechaza

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_response.TokenTests.test_token_vencido_se_rechaza.
- Resultado esperado: Aserciones del caso test_interview_response.TokenTests.test_token_vencido_se_rechaza.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-028 · el lugar escrito por el reclutador no inyecta html

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.EmailTests.test_el_lugar_escrito_por_el_reclutador_no_inyecta_html.
- Resultado esperado: Aserciones del caso test_interview_scheduling.EmailTests.test_el_lugar_escrito_por_el_reclutador_no_inyecta_html.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-029 · presencial incluye el lugar y no lleva boton

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.EmailTests.test_presencial_incluye_el_lugar_y_no_lleva_boton.
- Resultado esperado: Aserciones del caso test_interview_scheduling.EmailTests.test_presencial_incluye_el_lugar_y_no_lleva_boton.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-030 · un enlace virtual invalido no genera boton

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.EmailTests.test_un_enlace_virtual_invalido_no_genera_boton.
- Resultado esperado: Aserciones del caso test_interview_scheduling.EmailTests.test_un_enlace_virtual_invalido_no_genera_boton.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-031 · virtual incluye el enlace en texto y en boton

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.EmailTests.test_virtual_incluye_el_enlace_en_texto_y_en_boton.
- Resultado esperado: Aserciones del caso test_interview_scheduling.EmailTests.test_virtual_incluye_el_enlace_en_texto_y_en_boton.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-032 · enlaces unicos y validos

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.MeetingLinkTests.test_enlaces_unicos_y_validos.
- Resultado esperado: Aserciones del caso test_interview_scheduling.MeetingLinkTests.test_enlaces_unicos_y_validos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-033 · la franja exige el formato de las citas

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.SchemaTests.test_la_franja_exige_el_formato_de_las_citas.
- Resultado esperado: Aserciones del caso test_interview_scheduling.SchemaTests.test_la_franja_exige_el_formato_de_las_citas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-034 · modalidad se normaliza y se limita

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.SchemaTests.test_modalidad_se_normaliza_y_se_limita.
- Resultado esperado: Aserciones del caso test_interview_scheduling.SchemaTests.test_modalidad_se_normaliza_y_se_limita.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-035 · presencial exige lugar y virtual acepta solo enlaces http

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.SchemaTests.test_presencial_exige_lugar_y_virtual_acepta_solo_enlaces_http.
- Resultado esperado: Aserciones del caso test_interview_scheduling.SchemaTests.test_presencial_exige_lugar_y_virtual_acepta_solo_enlaces_http.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-036 · egresado sin correo no rompe

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_egresado_sin_correo_no_rompe.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_egresado_sin_correo_no_rompe.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-037 · la cita se guarda aunque falle el correo

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_la_cita_se_guarda_aunque_falle_el_correo.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_la_cita_se_guarda_aunque_falle_el_correo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-038 · no se cita en el pasado

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_no_se_cita_en_el_pasado.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_no_se_cita_en_el_pasado.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-039 · otra empresa no puede citar

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_otra_empresa_no_puede_citar.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_otra_empresa_no_puede_citar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-040 · presencial guarda el lugar y no genera enlace

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_presencial_guarda_el_lugar_y_no_genera_enlace.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_presencial_guarda_el_lugar_y_no_genera_enlace.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-041 · un solo correo y es el de la entrevista

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_un_solo_correo_y_es_el_de_la_entrevista.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_un_solo_correo_y_es_el_de_la_entrevista.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-042 · virtual con enlace propio lo respeta

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_virtual_con_enlace_propio_lo_respeta.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_virtual_con_enlace_propio_lo_respeta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-043 · virtual sin enlace genera la sala y avisa al egresado

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_interview_scheduling.ServiceTests.test_virtual_sin_enlace_genera_la_sala_y_avisa_al_egresado.
- Resultado esperado: Aserciones del caso test_interview_scheduling.ServiceTests.test_virtual_sin_enlace_genera_la_sala_y_avisa_al_egresado.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-044 · carrera sin area reconocida no se castiga

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_match_area_carrera.TestAreaDeLaCarrera.test_carrera_sin_area_reconocida_no_se_castiga.
- Resultado esperado: Aserciones del caso test_match_area_carrera.TestAreaDeLaCarrera.test_carrera_sin_area_reconocida_no_se_castiga.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-045 · industrial ve primero produccion que software

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_match_area_carrera.TestAreaDeLaCarrera.test_industrial_ve_primero_produccion_que_software.
- Resultado esperado: Aserciones del caso test_match_area_carrera.TestAreaDeLaCarrera.test_industrial_ve_primero_produccion_que_software.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-046 · sistemas ve primero software

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_match_area_carrera.TestAreaDeLaCarrera.test_sistemas_ve_primero_software.
- Resultado esperado: Aserciones del caso test_match_area_carrera.TestAreaDeLaCarrera.test_sistemas_ve_primero_software.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-001 · el administrador no reporta vacantes

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AccessTests.test_el_administrador_no_reporta_vacantes.
- Resultado esperado: Aserciones del caso test_moderation.AccessTests.test_el_administrador_no_reporta_vacantes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-002 · sin sesion no se puede reportar

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AccessTests.test_sin_sesion_no_se_puede_reportar.
- Resultado esperado: Aserciones del caso test_moderation.AccessTests.test_sin_sesion_no_se_puede_reportar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-003 · solo el administrador ve reportes y actua

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AccessTests.test_solo_el_administrador_ve_reportes_y_actua.
- Resultado esperado: Aserciones del caso test_moderation.AccessTests.test_solo_el_administrador_ve_reportes_y_actua.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-004 · validacion del reporte

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AccessTests.test_validacion_del_reporte.
- Resultado esperado: Aserciones del caso test_moderation.AccessTests.test_validacion_del_reporte.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-005 · busqueda exige tres caracteres

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_busqueda_exige_tres_caracteres.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_busqueda_exige_tres_caracteres.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-006 · descartar sin reportes pendientes

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_descartar_sin_reportes_pendientes.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_descartar_sin_reportes_pendientes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-007 · inhabilitar vacante resuelve reportes y deja historial

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_inhabilitar_vacante_resuelve_reportes_y_deja_historial.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_inhabilitar_vacante_resuelve_reportes_y_deja_historial.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-008 · la empresa no puede reabrir una vacante inhabilitada

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_la_empresa_no_puede_reabrir_una_vacante_inhabilitada.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_la_empresa_no_puede_reabrir_una_vacante_inhabilitada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-009 · las cuentas de administracion y la propia estan protegidas

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_las_cuentas_de_administracion_y_la_propia_estan_protegidas.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_las_cuentas_de_administracion_y_la_propia_estan_protegidas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-010 · no se inhabilita dos veces

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_no_se_inhabilita_dos_veces.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_no_se_inhabilita_dos_veces.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-011 · rehabilitar deja la vacante pausada no abierta

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_rehabilitar_deja_la_vacante_pausada_no_abierta.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_rehabilitar_deja_la_vacante_pausada_no_abierta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-012 · suspender corta las sesiones abiertas y reactivar las devuelve

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_suspender_corta_las_sesiones_abiertas_y_reactivar_las_devuelve.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_suspender_corta_las_sesiones_abiertas_y_reactivar_las_devuelve.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-013 · suspender empresa inhabilita cuentas y vacantes

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_suspender_empresa_inhabilita_cuentas_y_vacantes.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_suspender_empresa_inhabilita_cuentas_y_vacantes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-014 · un fallo del correo no deshace la inhabilitacion

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.AdminActionTests.test_un_fallo_del_correo_no_deshace_la_inhabilitacion.
- Resultado esperado: Aserciones del caso test_moderation.AdminActionTests.test_un_fallo_del_correo_no_deshace_la_inhabilitacion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-015 · el modelo de vacante acepta el estado inhabilitada

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.ModelTests.test_el_modelo_de_vacante_acepta_el_estado_inhabilitada.
- Resultado esperado: Aserciones del caso test_moderation.ModelTests.test_el_modelo_de_vacante_acepta_el_estado_inhabilitada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-016 · limite diario

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.ReportTests.test_limite_diario.
- Resultado esperado: Aserciones del caso test_moderation.ReportTests.test_limite_diario.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-017 · reporte registrado

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.ReportTests.test_reporte_registrado.
- Resultado esperado: Aserciones del caso test_moderation.ReportTests.test_reporte_registrado.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-018 · un borrador o inhabilitada no se reporta

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.ReportTests.test_un_borrador_o_inhabilitada_no_se_reporta.
- Resultado esperado: Aserciones del caso test_moderation.ReportTests.test_un_borrador_o_inhabilitada_no_se_reporta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-019 · un usuario reporta una vez

- Objetivo y requisito: OE6 / RF-016.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_moderation.ReportTests.test_un_usuario_reporta_una_vez.
- Resultado esperado: Aserciones del caso test_moderation.ReportTests.test_un_usuario_reporta_una_vez.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-001 · limite acotado

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.ConsultaTests.test_limite_acotado.
- Resultado esperado: Aserciones del caso test_notifications.ConsultaTests.test_limite_acotado.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-002 · listar marca leidas y cuenta no leidas

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.ConsultaTests.test_listar_marca_leidas_y_cuenta_no_leidas.
- Resultado esperado: Aserciones del caso test_notifications.ConsultaTests.test_listar_marca_leidas_y_cuenta_no_leidas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-003 · un reporte de vacante avisa a los superadmins

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.EnganchesTests.test_un_reporte_de_vacante_avisa_a_los_superadmins.
- Resultado esperado: Aserciones del caso test_notifications.EnganchesTests.test_un_reporte_de_vacante_avisa_a_los_superadmins.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-004 · commit solo si se pide

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_commit_solo_si_se_pide.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_commit_solo_si_se_pide.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-005 · crea un aviso por usuario sin repetir ni aceptar ids invalidos

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_crea_un_aviso_por_usuario_sin_repetir_ni_aceptar_ids_invalidos.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_crea_un_aviso_por_usuario_sin_repetir_ni_aceptar_ids_invalidos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-006 · destinatarios con error devuelven lista vacia

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_destinatarios_con_error_devuelven_lista_vacia.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_destinatarios_con_error_devuelven_lista_vacia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-007 · recorta tipo y titulo al tamano de la columna

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_recorta_tipo_y_titulo_al_tamano_de_la_columna.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_recorta_tipo_y_titulo_al_tamano_de_la_columna.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-008 · sin destinatarios no toca la base

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_sin_destinatarios_no_toca_la_base.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_sin_destinatarios_no_toca_la_base.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-009 · un fallo nunca rompe la operacion que lo origina

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.NotificarTests.test_un_fallo_nunca_rompe_la_operacion_que_lo_origina.
- Resultado esperado: Aserciones del caso test_notifications.NotificarTests.test_un_fallo_nunca_rompe_la_operacion_que_lo_origina.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-010 · get devuelve solo las del usuario del token

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.RouterTests.test_get_devuelve_solo_las_del_usuario_del_token.
- Resultado esperado: Aserciones del caso test_notifications.RouterTests.test_get_devuelve_solo_las_del_usuario_del_token.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-011 · leer propia confirma

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.RouterTests.test_leer_propia_confirma.
- Resultado esperado: Aserciones del caso test_notifications.RouterTests.test_leer_propia_confirma.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-012 · leer todas

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.RouterTests.test_leer_todas.
- Resultado esperado: Aserciones del caso test_notifications.RouterTests.test_leer_todas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-013 · leer una ajena o inexistente da 404

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.RouterTests.test_leer_una_ajena_o_inexistente_da_404.
- Resultado esperado: Aserciones del caso test_notifications.RouterTests.test_leer_una_ajena_o_inexistente_da_404.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-014 · sin sesion valida se rechaza

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_notifications.RouterTests.test_sin_sesion_valida_se_rechaza.
- Resultado esperado: Aserciones del caso test_notifications.RouterTests.test_sin_sesion_valida_se_rechaza.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-003 · codigo y aviso de cambio salen por brevo

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.BrevoDeliveryTests.test_codigo_y_aviso_de_cambio_salen_por_brevo.
- Resultado esperado: Aserciones del caso test_password_reset.BrevoDeliveryTests.test_codigo_y_aviso_de_cambio_salen_por_brevo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-004 · fallo del aviso no deshace el cambio

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.BrevoDeliveryTests.test_fallo_del_aviso_no_deshace_el_cambio.
- Resultado esperado: Aserciones del caso test_password_reset.BrevoDeliveryTests.test_fallo_del_aviso_no_deshace_el_cambio.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-005 · plantillas de seguridad

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.BrevoDeliveryTests.test_plantillas_de_seguridad.
- Resultado esperado: Aserciones del caso test_password_reset.BrevoDeliveryTests.test_plantillas_de_seguridad.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-006 · sin proveedor responde igual exista o no el correo

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.BrevoDeliveryTests.test_sin_proveedor_responde_igual_exista_o_no_el_correo.
- Resultado esperado: Aserciones del caso test_password_reset.BrevoDeliveryTests.test_sin_proveedor_responde_igual_exista_o_no_el_correo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-007 · complete flow and one time code

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.RecoveryTests.test_complete_flow_and_one_time_code.
- Resultado esperado: Aserciones del caso test_password_reset.RecoveryTests.test_complete_flow_and_one_time_code.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-008 · invalid attempts and delivery failure

- Objetivo y requisito: OE6 / RF-029.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_password_reset.RecoveryTests.test_invalid_attempts_and_delivery_failure.
- Resultado esperado: Aserciones del caso test_password_reset.RecoveryTests.test_invalid_attempts_and_delivery_failure.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-047 · does not extend where there are no cards

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.ColumnGridTest.test_does_not_extend_where_there_are_no_cards.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.ColumnGridTest.test_does_not_extend_where_there_are_no_cards.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-048 · fills missing headers and fixes misread number

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.ColumnGridTest.test_fills_missing_headers_and_fixes_misread_number.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.ColumnGridTest.test_fills_missing_headers_and_fixes_misread_number.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-049 · head value

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.ColumnGridTest.test_head_value.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.ColumnGridTest.test_head_value.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-050 · irregular headers are left alone

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.ColumnGridTest.test_irregular_headers_are_left_alone.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.ColumnGridTest.test_irregular_headers_are_left_alone.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-051 · boxes on the same height form one line

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.OcrLinesTest.test_boxes_on_the_same_height_form_one_line.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.OcrLinesTest.test_boxes_on_the_same_height_form_one_line.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-052 · list lines go through the sequential reader

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_pensum_ocr_layout.OcrLinesTest.test_list_lines_go_through_the_sequential_reader.
- Resultado esperado: Aserciones del caso test_pensum_ocr_layout.OcrLinesTest.test_list_lines_go_through_the_sequential_reader.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-053 · repartos y empresas

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_placement_stats.PlacementTests.test_repartos_y_empresas.
- Resultado esperado: Aserciones del caso test_placement_stats.PlacementTests.test_repartos_y_empresas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-054 · salario confidencial o no mensual no cuenta pero la contratacion si

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_placement_stats.PlacementTests.test_salario_confidencial_o_no_mensual_no_cuenta_pero_la_contratacion_si.
- Resultado esperado: Aserciones del caso test_placement_stats.PlacementTests.test_salario_confidencial_o_no_mensual_no_cuenta_pero_la_contratacion_si.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-055 · sin datos no inventa nada

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_placement_stats.PlacementTests.test_sin_datos_no_inventa_nada.
- Resultado esperado: Aserciones del caso test_placement_stats.PlacementTests.test_sin_datos_no_inventa_nada.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-056 · tasa y promedios salen de los registros

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_placement_stats.PlacementTests.test_tasa_y_promedios_salen_de_los_registros.
- Resultado esperado: Aserciones del caso test_placement_stats.PlacementTests.test_tasa_y_promedios_salen_de_los_registros.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-057 · un egresado con dos contrataciones cuenta una vez

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_placement_stats.PlacementTests.test_un_egresado_con_dos_contrataciones_cuenta_una_vez.
- Resultado esperado: Aserciones del caso test_placement_stats.PlacementTests.test_un_egresado_con_dos_contrataciones_cuenta_una_vez.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-015 · bajo el minimo hay conteos pero no tasas

- Objetivo y requisito: OE5 OE6 / RF-014.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_program_outcomes.ProgramOutcomesTests.test_bajo_el_minimo_hay_conteos_pero_no_tasas.
- Resultado esperado: Aserciones del caso test_program_outcomes.ProgramOutcomesTests.test_bajo_el_minimo_hay_conteos_pero_no_tasas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-016 · con muestra suficiente calcula tasa tiempos y afinidad

- Objetivo y requisito: OE5 OE6 / RF-014.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_program_outcomes.ProgramOutcomesTests.test_con_muestra_suficiente_calcula_tasa_tiempos_y_afinidad.
- Resultado esperado: Aserciones del caso test_program_outcomes.ProgramOutcomesTests.test_con_muestra_suficiente_calcula_tasa_tiempos_y_afinidad.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-017 · sin postulaciones solo hay ceros y ninguna tasa

- Objetivo y requisito: OE5 OE6 / RF-014.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_program_outcomes.ProgramOutcomesTests.test_sin_postulaciones_solo_hay_ceros_y_ninguna_tasa.
- Resultado esperado: Aserciones del caso test_program_outcomes.ProgramOutcomesTests.test_sin_postulaciones_solo_hay_ceros_y_ninguna_tasa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NLP-018 · un egresado con varias postulaciones cuenta una vez

- Objetivo y requisito: OE5 OE6 / RF-014.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_program_outcomes.ProgramOutcomesTests.test_un_egresado_con_varias_postulaciones_cuenta_una_vez.
- Resultado esperado: Aserciones del caso test_program_outcomes.ProgramOutcomesTests.test_un_egresado_con_varias_postulaciones_cuenta_una_vez.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-020 · las rutas publicas responden sin sesion

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_public_vacancy_routes.PublicRoutesTests.test_las_rutas_publicas_responden_sin_sesion.
- Resultado esperado: Aserciones del caso test_public_vacancy_routes.PublicRoutesTests.test_las_rutas_publicas_responden_sin_sesion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-021 · listado y detalle reciben la sesion opcional

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_public_vacancy_routes.PublicRoutesTests.test_listado_y_detalle_reciben_la_sesion_opcional.
- Resultado esperado: Aserciones del caso test_public_vacancy_routes.PublicRoutesTests.test_listado_y_detalle_reciben_la_sesion_opcional.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-058 · missing candidate fields are not fabricated

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterDataProvenanceTests.test_missing_candidate_fields_are_not_fabricated.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterDataProvenanceTests.test_missing_candidate_fields_are_not_fabricated.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-059 · verified graduate diploma metadata is exposed to recruiter

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterDataProvenanceTests.test_verified_graduate_diploma_metadata_is_exposed_to_recruiter.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterDataProvenanceTests.test_verified_graduate_diploma_metadata_is_exposed_to_recruiter.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-060 · application stores the affinity of the engine

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_application_stores_the_affinity_of_the_engine.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_application_stores_the_affinity_of_the_engine.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-061 · recruiter can get signed diploma url even when verified

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_recruiter_can_get_signed_diploma_url_even_when_verified.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_recruiter_can_get_signed_diploma_url_even_when_verified.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-062 · recruiter from other company cannot get candidate diploma url

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_recruiter_from_other_company_cannot_get_candidate_diploma_url.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_recruiter_from_other_company_cannot_get_candidate_diploma_url.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-063 · unknown application cannot move stage or email

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_unknown_application_cannot_move_stage_or_email.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_unknown_application_cannot_move_stage_or_email.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-064 · unknown vacancy cannot create fake application

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_unknown_vacancy_cannot_create_fake_application.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_unknown_vacancy_cannot_create_fake_application.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-065 · vacancy without recruiter does not create an imaginary one

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_vacancy_without_recruiter_does_not_create_an_imaginary_one.
- Resultado esperado: Aserciones del caso test_recruiter_data_provenance.RecruiterNoPhantomRecordsTests.test_vacancy_without_recruiter_does_not_create_an_imaginary_one.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-PRIV-005 · la autorizacion no viene dada y sin ella no se toca la base

- Objetivo y requisito: OE6 / RF-035.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_registration_consent.ConsentTest.test_la_autorizacion_no_viene_dada_y_sin_ella_no_se_toca_la_base.
- Resultado esperado: Aserciones del caso test_registration_consent.ConsentTest.test_la_autorizacion_no_viene_dada_y_sin_ella_no_se_toca_la_base.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-MATCH-003 · las blandas no se emparejan por coseno

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_semantic_match.TestMatchVectorial.test_las_blandas_no_se_emparejan_por_coseno.
- Resultado esperado: Aserciones del caso test_semantic_match.TestMatchVectorial.test_las_blandas_no_se_emparejan_por_coseno.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-MATCH-004 · requisito con otra redaccion se cubre por coseno

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_semantic_match.TestMatchVectorial.test_requisito_con_otra_redaccion_se_cubre_por_coseno.
- Resultado esperado: Aserciones del caso test_semantic_match.TestMatchVectorial.test_requisito_con_otra_redaccion_se_cubre_por_coseno.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-MATCH-005 · sin parecido sigue faltando

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_semantic_match.TestMatchVectorial.test_sin_parecido_sigue_faltando.
- Resultado esperado: Aserciones del caso test_semantic_match.TestMatchVectorial.test_sin_parecido_sigue_faltando.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EXT-066 · totals and monthly activity are read from database

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_superadmin_metrics.SuperAdminMetricsTests.test_totals_and_monthly_activity_are_read_from_database.
- Resultado esperado: Aserciones del caso test_superadmin_metrics.SuperAdminMetricsTests.test_totals_and_monthly_activity_are_read_from_database.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-EMP-034 · approved company and institution cannot be rejected

- Objetivo y requisito: OE6 / RF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_superadmin_rejection.RejectionTests.test_approved_company_and_institution_cannot_be_rejected.
- Resultado esperado: Aserciones del caso test_superadmin_rejection.RejectionTests.test_approved_company_and_institution_cannot_be_rejected.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-015 · all requested messages use vincula layout

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_transactional_notifications.TransactionalNotificationTests.test_all_requested_messages_use_vincula_layout.
- Resultado esperado: Aserciones del caso test_transactional_notifications.TransactionalNotificationTests.test_all_requested_messages_use_vincula_layout.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-016 · notify application created sends to graduate and recruiter

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_transactional_notifications.TransactionalNotificationTests.test_notify_application_created_sends_to_graduate_and_recruiter.
- Resultado esperado: Aserciones del caso test_transactional_notifications.TransactionalNotificationTests.test_notify_application_created_sends_to_graduate_and_recruiter.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-017 · returns false when brevo is not configured

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_transactional_notifications.TransactionalNotificationTests.test_returns_false_when_brevo_is_not_configured.
- Resultado esperado: Aserciones del caso test_transactional_notifications.TransactionalNotificationTests.test_returns_false_when_brevo_is_not_configured.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-NOT-018 · sends with brevo when api key is set

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_transactional_notifications.TransactionalNotificationTests.test_sends_with_brevo_when_api_key_is_set.
- Resultado esperado: Aserciones del caso test_transactional_notifications.TransactionalNotificationTests.test_sends_with_brevo_when_api_key_is_set.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-022 · rejects foreign site and empty owner

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_vacancy_update.VacancyUpdateTests.test_rejects_foreign_site_and_empty_owner.
- Resultado esperado: Aserciones del caso test_vacancy_update.VacancyUpdateTests.test_rejects_foreign_site_and_empty_owner.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-023 · saves site owner and skills keeping existing links

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_vacancy_update.VacancyUpdateTests.test_saves_site_owner_and_skills_keeping_existing_links.
- Resultado esperado: Aserciones del caso test_vacancy_update.VacancyUpdateTests.test_saves_site_owner_and_skills_keeping_existing_links.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-VAC-024 · untouched fields stay and null salary clears it

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py backend; localizar el método test_vacancy_update.VacancyUpdateTests.test_untouched_fields_stay_and_null_salary_clears_it.
- Resultado esperado: Aserciones del caso test_vacancy_update.VacancyUpdateTests.test_untouched_fields_stay_and_null_salary_clears_it.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Dobles según el método citado.
- Evidencia: logs/backend.json.

## CP-AUT-009 · no entra hasta activar y el enlace no es una sesion

- Objetivo y requisito: OE6 / RF-001.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_activacion.Activacion.test_no_entra_hasta_activar_y_el_enlace_no_es_una_sesion.
- Resultado esperado: Aserciones del caso tests_integration.test_activacion.Activacion.test_no_entra_hasta_activar_y_el_enlace_no_es_una_sesion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-AUT-010 · recuperar la contrasena tambien activa

- Objetivo y requisito: OE6 / RF-001.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_activacion.Activacion.test_recuperar_la_contrasena_tambien_activa.
- Resultado esperado: Aserciones del caso tests_integration.test_activacion.Activacion.test_recuperar_la_contrasena_tambien_activa.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EMP-035 · dos convenios con la misma ies y nombres distintos

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_convenios_varios.ConveniosVarios.test_dos_convenios_con_la_misma_ies_y_nombres_distintos.
- Resultado esperado: Aserciones del caso tests_integration.test_convenios_varios.ConveniosVarios.test_dos_convenios_con_la_misma_ies_y_nombres_distintos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EXT-067 · el correo lleva la retroalimentacion al destinatario correcto

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_correo_descarte.CorreoDeDescarte.test_el_correo_lleva_la_retroalimentacion_al_destinatario_correcto.
- Resultado esperado: Aserciones del caso tests_integration.test_correo_descarte.CorreoDeDescarte.test_el_correo_lleva_la_retroalimentacion_al_destinatario_correcto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-POST-014 · alcance visitas y conversion sin identificar a nadie

- Objetivo y requisito: OE6 / RF-019.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_embudo.Embudo.test_alcance_visitas_y_conversion_sin_identificar_a_nadie.
- Resultado esperado: Aserciones del caso tests_integration.test_embudo.Embudo.test_alcance_visitas_y_conversion_sin_identificar_a_nadie.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EXT-068 · fin anterior al inicio se rechaza y no se guarda

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_experiencia_fechas.ExperienciaConFechas.test_fin_anterior_al_inicio_se_rechaza_y_no_se_guarda.
- Resultado esperado: Aserciones del caso tests_integration.test_experiencia_fechas.ExperienciaConFechas.test_fin_anterior_al_inicio_se_rechaza_y_no_se_guarda.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-VAC-025 · privada persistente y sin postulacion

- Objetivo y requisito: OE6 / RF-031.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_favoritas.Favoritas.test_privada_persistente_y_sin_postulacion.
- Resultado esperado: Aserciones del caso tests_integration.test_favoritas.Favoritas.test_privada_persistente_y_sin_postulacion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EXT-069 · calendario y nota compartida solo para las partes

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_mis_entrevistas.MisEntrevistas.test_calendario_y_nota_compartida_solo_para_las_partes.
- Resultado esperado: Aserciones del caso tests_integration.test_mis_entrevistas.MisEntrevistas.test_calendario_y_nota_compartida_solo_para_las_partes.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EXT-070 · subir ver y quitar la foto

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_portada.Portada.test_subir_ver_y_quitar_la_foto.
- Resultado esperado: Aserciones del caso tests_integration.test_portada.Portada.test_subir_ver_y_quitar_la_foto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-005 · cambios de estado de empresa vacante y postulacion quedan auditados

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_cambios_de_estado_de_empresa_vacante_y_postulacion_quedan_auditados.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_cambios_de_estado_de_empresa_vacante_y_postulacion_quedan_auditados.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-006 · eventos json utc con ip y sin secretos

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_eventos_json_utc_con_ip_y_sin_secretos.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_eventos_json_utc_con_ip_y_sin_secretos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-007 · la aplicacion restringida sigue usando tablas con seguridad por filas

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_la_aplicacion_restringida_sigue_usando_tablas_con_seguridad_por_filas.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_la_aplicacion_restringida_sigue_usando_tablas_con_seguridad_por_filas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-008 · la identidad de la aplicacion solo puede agregar

- Objetivo y requisito: OE6 / RNF-006.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_la_identidad_de_la_aplicacion_solo_puede_agregar.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Auditoria.test_la_identidad_de_la_aplicacion_solo_puede_agregar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-009 · afinidad exige rol y pertenencia

- Objetivo y requisito: OE6 / RF-023.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Permisos.test_afinidad_exige_rol_y_pertenencia.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Permisos.test_afinidad_exige_rol_y_pertenencia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-SEG-010 · extraccion de pensum ya no es publica

- Objetivo y requisito: OE6 / RF-023.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Permisos.test_extraccion_de_pensum_ya_no_es_publica.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Permisos.test_extraccion_de_pensum_ya_no_es_publica.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-AUT-011 · cookie expiracion rotacion reutilizacion y salida

- Objetivo y requisito: OE6 / RNF-004 RF-036.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_cookie_expiracion_rotacion_reutilizacion_y_salida.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_cookie_expiracion_rotacion_reutilizacion_y_salida.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-AUT-012 · google conserva el acceso y entrega cookie

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_google_conserva_el_acceso_y_entrega_cookie.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_google_conserva_el_acceso_y_entrega_cookie.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-AUT-013 · suspension impide renovar

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_suspension_impide_renovar.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Sesiones.test_suspension_impide_renovar.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-006 · asesor y admin de empresa se disocian sin borrar la entidad

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_asesor_y_admin_de_empresa_se_disocian_sin_borrar_la_entidad.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_asesor_y_admin_de_empresa_se_disocian_sin_borrar_la_entidad.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-007 · descarga por rol sin datos ajenos

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_descarga_por_rol_sin_datos_ajenos.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_descarga_por_rol_sin_datos_ajenos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-008 · egresado borra sus archivos y no toca al otro candidato

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_egresado_borra_sus_archivos_y_no_toca_al_otro_candidato.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_egresado_borra_sus_archivos_y_no_toca_al_otro_candidato.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-009 · reclutador con una vacante y dos candidatos

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_reclutador_con_una_vacante_y_dos_candidatos.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_reclutador_con_una_vacante_y_dos_candidatos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-010 · si storage falla el tramite queda abierto

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_si_storage_falla_el_tramite_queda_abierto.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_si_storage_falla_el_tramite_queda_abierto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-PRIV-011 · superadmin queda rechazado con constancia

- Objetivo y requisito: OE6 / RNF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_superadmin_queda_rechazado_con_constancia.
- Resultado esperado: Aserciones del caso tests_integration.test_privacidad_sesiones_auditoria.Supresion.test_superadmin_queda_rechazado_con_constancia.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-MATCH-006 · encuentra una oferta situada despues de las primeras 50

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_recomendador_filtros.Filtros.test_encuentra_una_oferta_situada_despues_de_las_primeras_50.
- Resultado esperado: Aserciones del caso tests_integration.test_recomendador_filtros.Filtros.test_encuentra_una_oferta_situada_despues_de_las_primeras_50.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-MATCH-007 · coseno en el calculo que ve el usuario y actualizacion

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_recomendador_filtros.Vectores.test_coseno_en_el_calculo_que_ve_el_usuario_y_actualizacion.
- Resultado esperado: Aserciones del caso tests_integration.test_recomendador_filtros.Vectores.test_coseno_en_el_calculo_que_ve_el_usuario_y_actualizacion.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-MATCH-008 · proveedor caido declara solo reglas y postular sigue funcionando

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_recomendador_filtros.Vectores.test_proveedor_caido_declara_solo_reglas_y_postular_sigue_funcionando.
- Resultado esperado: Aserciones del caso tests_integration.test_recomendador_filtros.Vectores.test_proveedor_caido_declara_solo_reglas_y_postular_sigue_funcionando.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-MATCH-009 · supresion borra el vector del titular

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_recomendador_filtros.Vectores.test_supresion_borra_el_vector_del_titular.
- Resultado esperado: Aserciones del caso tests_integration.test_recomendador_filtros.Vectores.test_supresion_borra_el_vector_del_titular.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-EXT-071 · monto negativo o rango invertido se rechaza y se conserva

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_salario_vacante.SalarioDeVacante.test_monto_negativo_o_rango_invertido_se_rechaza_y_se_conserva.
- Resultado esperado: Aserciones del caso tests_integration.test_salario_vacante.SalarioDeVacante.test_monto_negativo_o_rango_invertido_se_rechaza_y_se_conserva.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-NOT-019 · avisa a las dos partes una sola vez

- Objetivo y requisito: OE6 / RF-022.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py integracion; localizar el método tests_integration.test_vencimientos.Vencimientos.test_avisa_a_las_dos_partes_una_sola_vez.
- Resultado esperado: Aserciones del caso tests_integration.test_vencimientos.Vencimientos.test_avisa_a_las_dos_partes_una_sola_vez.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; almacenamiento y proveedores sustituidos donde aplica.
- Evidencia: logs/integracion.json.

## CP-VAC-026 · U:\\Bolsa_de_empleo\\frontend\\tests\\closingDate.test.mjs

- Objetivo y requisito: OE6 / RF-017.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método closingDate.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\closingDate.test.mjs.
- Resultado esperado: Aserciones del caso closingDate.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\closingDate.test.mjs.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-RAG-024 · solo sugiere lo que no está en el perfil y respeta el máximo de habilidades

- Objetivo y requisito: OE4 OE6 / RF-038.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método cvSuggestions.test.mjs / solo sugiere lo que no está en el perfil y respeta el máximo de habilidades.
- Resultado esperado: Aserciones del caso cvSuggestions.test.mjs / solo sugiere lo que no está en el perfil y respeta el máximo de habilidades.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-RAG-025 · propone la experiencia leída y la guarda en la trayectoria con el formato del formulario

- Objetivo y requisito: OE4 OE6 / RF-038.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método cvSuggestions.test.mjs / propone la experiencia leída y la guarda en la trayectoria con el formato del formulario.
- Resultado esperado: Aserciones del caso cvSuggestions.test.mjs / propone la experiencia leída y la guarda en la trayectoria con el formato del formulario.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-EXT-072 · U:\\Bolsa_de_empleo\\frontend\\tests\\departmentForCity.test.mjs

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método departmentForCity.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\departmentForCity.test.mjs.
- Resultado esperado: Aserciones del caso departmentForCity.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\departmentForCity.test.mjs.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-001 · nombres de hoja y de archivo seguros

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / nombres de hoja y de archivo seguros.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / nombres de hoja y de archivo seguros.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-002 · resumen de plataforma: omite los indicadores que no cargaron

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / resumen de plataforma: omite los indicadores que no cargaron.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / resumen de plataforma: omite los indicadores que no cargaron.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-003 · métricas por periodo: totales y fila de crecimiento

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / métricas por periodo: totales y fila de crecimiento.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / métricas por periodo: totales y fila de crecimiento.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-004 · trazabilidad: cinco hojas, semáforo de cobertura y valores con su formato

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / trazabilidad: cinco hojas, semáforo de cobertura y valores con su formato.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / trazabilidad: cinco hojas, semáforo de cobertura y valores con su formato.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-005 · trazabilidad con muestra insuficiente: no publica tasas

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / trazabilidad con muestra insuficiente: no publica tasas.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / trazabilidad con muestra insuficiente: no publica tasas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-006 · vacantes: estados con color, fechas reales y sin fechas inventadas

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / vacantes: estados con color, fechas reales y sin fechas inventadas.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / vacantes: estados con color, fechas reales y sin fechas inventadas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-007 · candidatos: afinidad como porcentaje y semáforo

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / candidatos: afinidad como porcentaje y semáforo.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / candidatos: afinidad como porcentaje y semáforo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-008 · una tabla vacía muestra un aviso en vez de quedar en blanco

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / una tabla vacía muestra un aviso en vez de quedar en blanco.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / una tabla vacía muestra un aviso en vez de quedar en blanco.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-009 · un texto que parece fórmula se guarda como texto

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / un texto que parece fórmula se guarda como texto.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / un texto que parece fórmula se guarda como texto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-REP-010 · membrete institucional: datos registrados en cada hoja y logo solo si existe

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método excelExport.test.mjs / membrete institucional: datos registrados en cada hoja y logo solo si existe.
- Resultado esperado: Aserciones del caso excelExport.test.mjs / membrete institucional: datos registrados en cada hoja y logo solo si existe.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-EXT-073 · la entrevista es pasada desde el día siguiente, no el mismo día

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método interviewDates.test.mjs / la entrevista es pasada desde el día siguiente, no el mismo día.
- Resultado esperado: Aserciones del caso interviewDates.test.mjs / la entrevista es pasada desde el día siguiente, no el mismo día.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-POST-015 · las cifras históricas provienen de los meses consultados y no del rango visible

- Objetivo y requisito: OE6 / RF-019.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método platformAnalytics.test.mjs / las cifras históricas provienen de los meses consultados y no del rango visible.
- Resultado esperado: Aserciones del caso platformAnalytics.test.mjs / las cifras históricas provienen de los meses consultados y no del rango visible.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-POST-016 · sin datos de la API no se dibujan cifras de ejemplo

- Objetivo y requisito: OE6 / RF-019.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método platformAnalytics.test.mjs / sin datos de la API no se dibujan cifras de ejemplo.
- Resultado esperado: Aserciones del caso platformAnalytics.test.mjs / sin datos de la API no se dibujan cifras de ejemplo.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-AUT-014 · detecta un token a punto de vencer

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método session.test.mjs / detecta un token a punto de vencer.
- Resultado esperado: Aserciones del caso session.test.mjs / detecta un token a punto de vencer.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-AUT-015 · renueva antes de pedir y una sola vez para peticiones simultáneas

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método session.test.mjs / renueva antes de pedir y una sola vez para peticiones simultáneas.
- Resultado esperado: Aserciones del caso session.test.mjs / renueva antes de pedir y una sola vez para peticiones simultáneas.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-AUT-016 · tras un 401 renueva y reintenta

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método session.test.mjs / tras un 401 renueva y reintenta.
- Resultado esperado: Aserciones del caso session.test.mjs / tras un 401 renueva y reintenta.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-AUT-017 · si la renovación se rechaza, cierra la sesión

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método session.test.mjs / si la renovación se rechaza, cierra la sesión.
- Resultado esperado: Aserciones del caso session.test.mjs / si la renovación se rechaza, cierra la sesión.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-AUT-018 · el inicio de sesión envía y recibe la cookie, sin reintentos

- Objetivo y requisito: OE6 / RNF-004.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método session.test.mjs / el inicio de sesión envía y recibe la cookie, sin reintentos.
- Resultado esperado: Aserciones del caso session.test.mjs / el inicio de sesión envía y recibe la cookie, sin reintentos.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-EXT-074 · el sustantivo concuerda con la cantidad

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método textHelpers.test.mjs / el sustantivo concuerda con la cantidad.
- Resultado esperado: Aserciones del caso textHelpers.test.mjs / el sustantivo concuerda con la cantidad.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-EXT-075 · las iniciales no cuentan el tratamiento

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método textHelpers.test.mjs / las iniciales no cuentan el tratamiento.
- Resultado esperado: Aserciones del caso textHelpers.test.mjs / las iniciales no cuentan el tratamiento.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-EXT-076 · la fecha acepta un día o un instante con hora, y una ilegible no rompe la vista

- Objetivo y requisito: OE6 / Regresión adicional del producto.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método textHelpers.test.mjs / la fecha acepta un día o un instante con hora, y una ilegible no rompe la vista.
- Resultado esperado: Aserciones del caso textHelpers.test.mjs / la fecha acepta un día o un instante con hora, y una ilegible no rompe la vista.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-VAC-027 · U:\\Bolsa_de_empleo\\frontend\\tests\\vacancyEdit.test.mjs

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método vacancyEdit.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\vacancyEdit.test.mjs.
- Resultado esperado: Aserciones del caso vacancyEdit.test.mjs / U:\\Bolsa_de_empleo\\frontend\\tests\\vacancyEdit.test.mjs.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-VAC-028 · el cargo define sugerencias específicas aunque el área sea general

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método vacancySkillSuggestions.test.mjs / el cargo define sugerencias específicas aunque el área sea general.
- Resultado esperado: Aserciones del caso vacancySkillSuggestions.test.mjs / el cargo define sugerencias específicas aunque el área sea general.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-VAC-029 · las carreras de la vacante amplían las sugerencias y "sistemas" suelto no la vuelve de software

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método vacancySkillSuggestions.test.mjs / las carreras de la vacante amplían las sugerencias y "sistemas" suelto no la vuelve de software.
- Resultado esperado: Aserciones del caso vacancySkillSuggestions.test.mjs / las carreras de la vacante amplían las sugerencias y "sistemas" suelto no la vuelve de software.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-VAC-030 · el área orienta si el cargo no tiene especialidad y no se inventan requisitos sin contexto

- Objetivo y requisito: OE6 / RF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Ejecutar scripts/suites.py frontend; localizar el método vacancySkillSuggestions.test.mjs / el área orienta si el cargo no tiene especialidad y no se inventan requisitos sin contexto.
- Resultado esperado: Aserciones del caso vacancySkillSuggestions.test.mjs / el área orienta si el cargo no tiene especialidad y no se inventan requisitos sin contexto.
- Observado: Todas las aserciones ejecutadas sin error.
- Estado: APROBADO.
- Condiciones: Datos de prueba en Node.
- Evidencia: logs/frontend.json.

## CP-ARCH-005 · Extracción de texto, ronda 1

- Objetivo y requisito: OE6 / RNF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; agrupar por ronda.
- Resultado esperado: Recuperar las tres líneas de referencia y marca final de cada CV. P95 ≤ 5 s.
- Observado: {'n': 20, 'min_ms': 4.028500000003987, 'mediana_ms': 8.184149999976853, 'p95_ms': 12.396800000033181, 'max_ms': 12.810900000090442, 'operacion': 'CV', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Procesamiento local en memoria, sin carga ni guardado.
- Evidencia: trazas/cv.json.

## CP-ARCH-006 · Extracción de texto, ronda 2

- Objetivo y requisito: OE6 / RNF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; agrupar por ronda.
- Resultado esperado: Recuperar las tres líneas de referencia y marca final de cada CV. P95 ≤ 5 s.
- Observado: {'n': 20, 'min_ms': 4.047000000014123, 'mediana_ms': 9.40590000004704, 'p95_ms': 40.772700000047735, 'max_ms': 42.74499999996806, 'operacion': 'CV', 'ronda': 2, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Procesamiento local en memoria, sin carga ni guardado.
- Evidencia: trazas/cv.json.

## CP-ARCH-007 · Extracción de texto, ronda 3

- Objetivo y requisito: OE6 / RNF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; agrupar por ronda.
- Resultado esperado: Recuperar las tres líneas de referencia y marca final de cada CV. P95 ≤ 5 s.
- Observado: {'n': 20, 'min_ms': 4.095399999982874, 'mediana_ms': 8.704249999993863, 'p95_ms': 12.678899999968962, 'max_ms': 13.22010000001228, 'operacion': 'CV', 'ronda': 3, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Procesamiento local en memoria, sin carga ni guardado.
- Evidencia: trazas/cv.json.

## CP-ARCH-008 · vacio

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; invocar extract_cv_text.
- Resultado esperado: Rechazar entrada inválida con HTTPException 400.
- Observado: 400.
- Estado: APROBADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: trazas/cv_invalidos.json.

## CP-ARCH-009 · extension_falsa

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; invocar extract_cv_text.
- Resultado esperado: Rechazar entrada inválida con HTTPException 400.
- Observado: 400.
- Estado: APROBADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: trazas/cv_invalidos.json.

## CP-ARCH-010 · truncado

- Objetivo y requisito: OE6 / RF-005.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; invocar extract_cv_text.
- Resultado esperado: Rechazar entrada inválida con HTTPException 400.
- Observado: 400.
- Estado: APROBADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: trazas/cv_invalidos.json.

## CP-ARCH-011 · Lectura de 24 entradas de asignaturas, texto

- Objetivo y requisito: OE6 / RF-040.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; generar 4 columnas con 6 entradas.
- Resultado esperado: Identificar 4 semestres y 24 entradas impresas (se repiten 8 nombres).
- Observado: 24 entradas; 0.02 s.
- Estado: APROBADO.
- Condiciones: PDF sintético.
- Evidencia: trazas/pensum_texto.json.

## CP-ARCH-012 · Lectura de 24 entradas de asignaturas, ocr

- Objetivo y requisito: OE6 / RF-040.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; generar 4 columnas con 6 entradas.
- Resultado esperado: Identificar 4 semestres y 24 entradas impresas (se repiten 8 nombres).
- Observado: 24 entradas; 4.67 s.
- Estado: APROBADO.
- Condiciones: PDF sintético.
- Evidencia: trazas/pensum_ocr.json.

## CP-NLP-019 · Procesamiento de un fragmento de vacante por llamada, 20 textos

- Objetivo y requisito: OE5 OE6 / RF-027.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/pilotos.py; extract_skills sobre 20 fragmentos.
- Resultado esperado: Completar cada extracción en menos de 5 s.
- Observado: {'n': 20, 'min_ms': 0.5022000000280968, 'mediana_ms': 0.960350000013932, 'p95_ms': 1.3910000000123546, 'max_ms': 12.95859999993354, 'operacion': 'NLP', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Taxonomía local.
- Evidencia: trazas/nlp.json.

## CP-DOC-001 · Dependencias entre dominios del backend

- Objetivo y requisito: OE1 OE2 OE6 / RNF-001.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/inventario.py; inspeccionar las importaciones estáticas entre dominios.
- Resultado esperado: Ausencia de ciclos entre módulos de dominio.
- Observado: 11 pares con importaciones en ambos sentidos.
- Estado: FALLIDO.
- Condiciones: Incluye importaciones diferidas dentro de funciones.
- Evidencia: trazas/arquitectura.json.

## CP-ACC-001 · Chrome 320px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_login_320.png.

## CP-ACC-002 · Chrome 320px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_registro-egresado_320.png.

## CP-ACC-003 · Chrome 768px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_login_768.png.

## CP-ACC-004 · Chrome 768px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_registro-egresado_768.png.

## CP-ACC-005 · Chrome 1440px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_login_1440.png.

## CP-ACC-006 · Chrome 1440px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chrome.json | capturas/Chrome_registro-egresado_1440.png.

## CP-ACC-007 · Edge 320px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_login_320.png.

## CP-ACC-008 · Edge 320px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_registro-egresado_320.png.

## CP-ACC-009 · Edge 768px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_login_768.png.

## CP-ACC-010 · Edge 768px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_registro-egresado_768.png.

## CP-ACC-011 · Edge 1440px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_login_1440.png.

## CP-ACC-012 · Edge 1440px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Edge.json | capturas/Edge_registro-egresado_1440.png.

## CP-ACC-013 · Chromium 320px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_login_320.png.

## CP-ACC-014 · Chromium 320px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_registro-egresado_320.png.

## CP-ACC-015 · Chromium 768px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_login_768.png.

## CP-ACC-016 · Chromium 768px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_registro-egresado_768.png.

## CP-ACC-017 · Chromium 1440px /login

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 10 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_login_1440.png.

## CP-ACC-018 · Chromium 1440px /registro-egresado

- Objetivo y requisito: OE2 OE6 / RNF-008 RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/ui_local.py y medir_ui.cjs; navegar desde documento nuevo.
- Resultado esperado: Campos visibles sin desborde horizontal ni excepciones de JavaScript.
- Observado: 1 navegación(es), foco inicial al pulsar Tab: A, controles sin nombre: [].
- Estado: APROBADO.
- Condiciones: Frontend real, tráfico exterior bloqueado.
- Evidencia: trazas/Chromium.json | capturas/Chromium_registro-egresado_1440.png.

## CP-REN-001 · Navegación autenticada admin_ies

- Objetivo y requisito: OE6 / RF-014.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py; navegar tras login y esperar contenido visible.
- Resultado esperado: Ver sección de resultados del programa o primera vacante sintética.
- Observado: {'n': 10, 'min_ms': 341.70000000006985, 'mediana_ms': 413.5999999999767, 'p95_ms': 1043.0999999999767, 'max_ms': 1043.0999999999767, 'operacion': 'Pantalla admin_ies', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: 100 vacantes, Chrome local.
- Evidencia: trazas/roles.json | capturas/flujo_admin_ies.png.

## CP-REN-002 · Navegación autenticada egresado

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py; navegar tras login y esperar contenido visible.
- Resultado esperado: Ver sección de resultados del programa o primera vacante sintética.
- Observado: {'n': 10, 'min_ms': 312.0999999999767, 'mediana_ms': 333.6499999999651, 'p95_ms': 600.5, 'max_ms': 600.5, 'operacion': 'Pantalla egresado', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: 100 vacantes, Chrome local.
- Evidencia: trazas/roles.json | capturas/flujo_egresado.png.

## CP-REN-003 · catalogo ronda 1

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 14.742, 'mediana_ms': 16.360500000000002, 'p95_ms': 21.482, 'max_ms': 83.535, 'operacion': 'HTTP catalogo', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-004 · catalogo ronda 2

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 14.138, 'mediana_ms': 16.4005, 'p95_ms': 20.284, 'max_ms': 32.082, 'operacion': 'HTTP catalogo', 'ronda': 2, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-005 · catalogo ronda 3

- Objetivo y requisito: OE6 / RF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 13.842, 'mediana_ms': 15.990000000000002, 'p95_ms': 19.653, 'max_ms': 88.016, 'operacion': 'HTTP catalogo', 'ronda': 3, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-006 · modalidad ronda 1

- Objetivo y requisito: OE6 / RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 13.009, 'mediana_ms': 14.3155, 'p95_ms': 16.541, 'max_ms': 18.288, 'operacion': 'HTTP modalidad', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-007 · modalidad ronda 2

- Objetivo y requisito: OE6 / RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 13.123, 'mediana_ms': 14.539, 'p95_ms': 17.665, 'max_ms': 84.358, 'operacion': 'HTTP modalidad', 'ronda': 2, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-008 · modalidad ronda 3

- Objetivo y requisito: OE6 / RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: Máximo HTTP entre consulta y recepción por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 13.004, 'mediana_ms': 14.303, 'p95_ms': 16.393, 'max_ms': 19.276, 'operacion': 'HTTP modalidad', 'ronda': 3, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Datos sintéticos, servicio HTTP y BD reales.
- Evidencia: trazas/http.json.

## CP-REN-009 · recomendaciones ronda 1

- Objetivo y requisito: OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: P95 del tramo vectorial por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 7.69, 'mediana_ms': 8.82, 'p95_ms': 10.22, 'max_ms': 19.38, 'operacion': 'Tramo vectorial', 'ronda': 1, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Vectores sintéticos precargados; SQL y coseno de la aplicación.
- Evidencia: trazas/http.json.

## CP-REN-010 · recomendaciones ronda 2

- Objetivo y requisito: OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: P95 del tramo vectorial por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 7.99, 'mediana_ms': 8.67, 'p95_ms': 10.23, 'max_ms': 23.29, 'operacion': 'Tramo vectorial', 'ronda': 2, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Vectores sintéticos precargados; SQL y coseno de la aplicación.
- Evidencia: trazas/http.json.

## CP-REN-011 · recomendaciones ronda 3

- Objetivo y requisito: OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 5 calentamientos y 100 solicitudes medidas.
- Resultado esperado: P95 del tramo vectorial por debajo del criterio.
- Observado: {'n': 100, 'min_ms': 8.05, 'mediana_ms': 8.5, 'p95_ms': 10.51, 'max_ms': 13.6, 'operacion': 'Tramo vectorial', 'ronda': 3, 'errores': 0}.
- Estado: APROBADO.
- Condiciones: Vectores sintéticos precargados; SQL y coseno de la aplicación.
- Evidencia: trazas/http.json.

## CP-REN-012 · Carga local con 1 usuarios

- Objetivo y requisito: OE6 / RF-009 RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 30 s de calentamiento y 120 s medidos, pausa de 1 s.
- Resultado esperado: Verificar que cada respuesta contenga vacantes y que el filtro corresponda.
- Observado: {'n': 115, 'min_ms': 15.413, 'mediana_ms': 43.368, 'p95_ms': 52.459, 'max_ms': 66.345, 'operacion': 'Carga 1 usuarios', 'ronda': 1, 'errores': 0, 'solicitudes_s': 0.9583333333333334}.
- Estado: APROBADO.
- Condiciones: Mezcla alternada de catálogo y modalidad.
- Evidencia: trazas/http.json.

## CP-REN-013 · Carga local con 5 usuarios

- Objetivo y requisito: OE6 / RF-009 RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 30 s de calentamiento y 120 s medidos, pausa de 1 s.
- Resultado esperado: Verificar que cada respuesta contenga vacantes y que el filtro corresponda.
- Observado: {'n': 564, 'min_ms': 16.536, 'mediana_ms': 60.633, 'p95_ms': 95.867, 'max_ms': 205.553, 'operacion': 'Carga 5 usuarios', 'ronda': 1, 'errores': 0, 'solicitudes_s': 4.7}.
- Estado: APROBADO.
- Condiciones: Mezcla alternada de catálogo y modalidad.
- Evidencia: trazas/http.json.

## CP-REN-014 · Carga local con 10 usuarios

- Objetivo y requisito: OE6 / RF-009 RF-028.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/rendimiento.py; 30 s de calentamiento y 120 s medidos, pausa de 1 s.
- Resultado esperado: Verificar que cada respuesta contenga vacantes y que el filtro corresponda.
- Observado: {'n': 1118, 'min_ms': 14.857, 'mediana_ms': 67.231, 'p95_ms': 124.51, 'max_ms': 366.407, 'operacion': 'Carga 10 usuarios', 'ronda': 1, 'errores': 0, 'solicitudes_s': 9.316666666666666}.
- Estado: APROBADO.
- Condiciones: Mezcla alternada de catálogo y modalidad.
- Evidencia: trazas/http.json.

## CP-AUT-019 · Costo de bcrypt y comprobación de credenciales

- Objetivo y requisito: OE6 / RNF-003.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Costo mínimo 8 y coincidencia solo con el texto original.
- Observado: Factor 12.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-PERF-014 · Guardar formación complementaria y leerla en una nueva solicitud

- Objetivo y requisito: OE6 / RF-021.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: HTTP 200 y registro recuperable.
- Observado: HTTP 200; coincidencia True.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-PERF-015 · Experiencia con fecha de fin anterior al inicio

- Objetivo y requisito: OE6 / RF-020 RNF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Rechazar el intervalo y conservar el estado anterior.
- Observado: HTTP 422; intervalo persistido: False.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-PERF-016 · Origen de la institución del historial académico

- Objetivo y requisito: OE6 / RF-033.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: El nombre oficial se conserva al actualizar datos editables.
- Observado: Nombre de origen conservado: True.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-POST-017 · Postular dos veces a la misma vacante

- Objetivo y requisito: OE6 / RF-010.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Una postulación persistida y segunda petición rechazada.
- Observado: HTTP 201/400; filas 1.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-POST-018 · La nueva postulación aparece en el historial del egresado

- Objetivo y requisito: OE6 / RF-018.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Leer exactamente una entrada del titular.
- Observado: HTTP 200; entradas 1.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-VAC-031 · Salario mínimo negativo en edición de vacante

- Objetivo y requisito: OE6 / RF-026 RNF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Rechazar monto negativo y preservar el salario.
- Observado: HTTP 422; salario conservado: True.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-POST-019 · Cambio de fase y lectura posterior del tablero

- Objetivo y requisito: OE6 / RF-032.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujos_negocio.py; reproducir en un clúster nuevo.
- Resultado esperado: Fase entrevista persistida y candidato identificable en el tablero.
- Observado: HTTP 200/200; fase entrevista.
- Estado: APROBADO.
- Condiciones: PostgreSQL real; firma de URL de CV simulada.
- Evidencia: trazas/flujos_negocio.json.

## CP-PERF-017 · Cálculo ponderado de completitud

- Objetivo y requisito: OE6 / RF-030.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: node scripts/puntaje.mjs.
- Resultado esperado: Puntajes 0, 20, 0 y 35 en los cuatro perfiles.
- Observado: [0, 20, 0, 35].
- Estado: APROBADO.
- Condiciones: Función de frontend real; sin persistencia.
- Evidencia: trazas/puntaje.json.

## CP-NOT-020 · Correo de cambio de fase al egresado

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/correo_local.py.
- Resultado esperado: Una plantilla entregada al buzón local del egresado del caso.
- Observado: HTTP 200; mensajes 1; destinatario correcto True.
- Estado: APROBADO.
- Condiciones: Adaptador de entrega Brevo sustituido por buzón en memoria.
- Evidencia: trazas/buzon_local.json.

## CP-POST-020 · Retroalimentación escrita al confirmar descarte

- Objetivo y requisito: OE6 / RF-024.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/correo_local.py; comparar el texto enviado al mover la candidatura con el mensaje capturado.
- Resultado esperado: El correo contiene la retroalimentación que escribió el reclutador.
- Observado: Texto del reclutador presente en la plantilla: True.
- Estado: APROBADO.
- Condiciones: Solo entrega simulada.
- Evidencia: trazas/buzon_local.json.

## CP-ACC-019 · Acordeón FAQ de egresado_a

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde reviso la verificación de mi cuenta?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-ACC-020 · Acordeón FAQ de reclutador

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde encuentro las vacantes de mi empresa?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-ACC-021 · Acordeón FAQ de admin_empresa

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde consulto la aprobación de mi empresa?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-ACC-022 · Acordeón FAQ de admin_ies

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde reviso el estado de la institución?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-ACC-023 · Acordeón FAQ de asesor_ies

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde reviso las solicitudes de egresados?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-ACC-024 · Acordeón FAQ de super

- Objetivo y requisito: OE2 OE6 / RF-034 RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: scripts/flujo_roles.py --faq; abrir Configuración y Ayuda; operar el control con teclado.
- Resultado esperado: Abrir con Enter y cerrar con Espacio la primera pregunta del rol.
- Observado: ¿Dónde reviso las empresas pendientes?.
- Estado: APROBADO.
- Condiciones: Datos de cuentas sintéticas.
- Evidencia: trazas/faq.json.

## CP-MATCH-010 · Pertinencia de embeddings en las 100 parejas

- Objetivo y requisito: OE3 OE6 / RF-011.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Etiquetas previas y salida del proveedor real.
- Observado: Faltan consenso independiente y destino/presupuesto de inferencia..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: referencia_ia/perfiles_vacantes.json.

## CP-RAG-026 · Evaluación de 20 respuestas de referencia y entrevistas

- Objetivo y requisito: OE4 OE6 / RF-037 RF-038 RF-039.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Contrastar cada afirmación y turno con sus fuentes.
- Observado: Hay fragmentos recuperados. Faltan etiquetas humanas y ejecución con proveedor de prueba..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: referencia_ia/escenarios_rag.json.

## CP-NLP-020 · Precisión de habilidades y brechas de cinco planes

- Objetivo y requisito: OE5 OE6 / RF-041 RF-027.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Contrastar extracciones con anotaciones de los autores.
- Observado: Faltan etiquetas independientes y consenso..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: referencia_ia/planes_estudio.json.

## CP-COMP-001 · Versiones pendientes de Firefox, Safari, Chrome y Edge

- Objetivo y requisito: OE2 OE6 / RNF-009.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Ejecutar ambas versiones estables de los cuatro navegadores.
- Observado: Solo se verificó una versión de Chrome y Edge; Chromium adicional..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: trazas/Chrome.json | trazas/Edge.json.

## CP-REP-011 · Apertura manual de Excel

- Objetivo y requisito: OE5 OE6 / RF-015.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Abrir y contrastar las hojas y celdas en Excel de escritorio.
- Observado: Pendiente apertura por un autor y registro de versión..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: muestras_excel/trazabilidad.xlsx.

## CP-NOT-021 · Entrega real al destinatario

- Objetivo y requisito: OE6 / RF-013.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Recibir el correo transaccional en un buzón de pruebas y relacionarlo con el evento.
- Observado: Falta buzón/proveedor de pruebas confirmado. El backend actual utiliza Brevo por HTTPS..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: logs/backend.json.

## CP-ACC-025 · Revisión manual completa de accesibilidad

- Objetivo y requisito: OE2 OE6 / RNF-008 RF-034.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Completar recorrido de teclado, contraste y revisión de criterios aplicables por pantalla.
- Observado: Se verificó el acordeón con teclado en seis roles. Queda la evaluación completa de los criterios aplicables..
- Estado: NO_EJECUTADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: evaluacion_humana/Guia_para_los_autores.md.

## CP-SEG-011 · Configuración de transporte del despliegue

- Objetivo y requisito: OE6 / RNF-002.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Verificar los controles de transporte en un destino de ensayo equivalente.
- Observado: El protocolo delimita esta campaña al entorno local..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: requisitos_fdc125.csv.

## CP-DOC-002 · Rol que aprueba el alta empresarial

- Objetivo y requisito: OE1 OE2 OE6 / RF-006 RF-007.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Definición institucional coherente de quién puede aprobar.
- Observado: RF-006 menciona superadministrador y RF-007 administrador IES. Requiere decisión académica..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: requisitos_fdc125.csv.

## CP-INT-001 · Sesiones internas de interacción de los dos autores

- Objetivo y requisito: OE2 OE6 / RNF-008.
- Preparación: Entorno local de ambiente.json; consultar instrumento o fixture indicado.
- Entrada y pasos: Seguir el plan 01 y el instrumento correspondiente..
- Resultado esperado: Registrar resultados individuales, tiempo, errores y asistencia.
- Observado: Pendientes ambos participantes..
- Estado: BLOQUEADO.
- Condiciones: Véase el protocolo de la familia.
- Evidencia: evaluacion_humana/sesiones.csv.
