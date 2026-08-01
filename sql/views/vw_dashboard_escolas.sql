--
-- PostgreSQL database dump
--

\restrict lkzTvwBczvPtFYpczBLdc768GOraOhuhl9fIm1bb2Co6OgOqCrAcN9aIrTzcVV1

-- Dumped from database version 15.18 (Debian 15.18-0+deb12u1)
-- Dumped by pg_dump version 15.18 (Debian 15.18-0+deb12u1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: vw_dashboard_escolas; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_dashboard_escolas AS
 SELECT r.posicao_geral,
    r.co_escola,
    COALESCE(r.no_escola, 'Escola não identificada'::text) AS no_escola,
    r.no_municipio_escola AS municipio,
    r.sg_uf_escola AS uf,
    r.tp_dependencia_adm_escola,
        CASE r.tp_dependencia_adm_escola
            WHEN 1 THEN 'Federal'::text
            WHEN 2 THEN 'Estadual'::text
            WHEN 3 THEN 'Municipal'::text
            WHEN 4 THEN 'Privada'::text
            ELSE 'Não informada'::text
        END AS dependencia_administrativa,
    r.qt_registros,
    r.qt_resultados_completos,
    round(((100.0 * (r.qt_resultados_completos)::numeric) / (NULLIF(r.qt_registros, 0))::numeric), 2) AS taxa_resultados_completos,
    r.media_cn,
    r.media_ch,
    r.media_lc,
    r.media_mt,
    r.media_redacao,
    r.media_geral_5_areas,
    r.posicao_cn,
    r.posicao_ch,
    r.posicao_lc,
    r.posicao_mt,
    r.posicao_redacao
   FROM public.vw_ranking_escolas_publicas r;


--
-- PostgreSQL database dump complete
--

\unrestrict lkzTvwBczvPtFYpczBLdc768GOraOhuhl9fIm1bb2Co6OgOqCrAcN9aIrTzcVV1

