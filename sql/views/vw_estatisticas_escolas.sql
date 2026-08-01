--
-- PostgreSQL database dump
--

\restrict FEnW3Pf54JSD358ziRsj7AgTJGzPmxDyfSGLMYSVLCagISkebUKz58MfoEJhEqn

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
-- Name: vw_estatisticas_escolas; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_estatisticas_escolas AS
 SELECT r.co_escola,
    e.no_escola,
    r.no_municipio_escola,
    r.sg_uf_escola,
    r.tp_dependencia_adm_escola,
    count(*) AS qt_registros,
    count(*) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_cn IS NOT NULL) AND (r.nu_nota_ch IS NOT NULL) AND (r.nu_nota_lc IS NOT NULL) AND (r.nu_nota_mt IS NOT NULL) AND (r.nu_nota_redacao IS NOT NULL))) AS qt_resultados_completos,
    round(avg(r.nu_nota_cn) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_cn,
    round(avg(r.nu_nota_ch) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_ch,
    round(avg(r.nu_nota_lc) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_lc,
    round(avg(r.nu_nota_mt) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_mt,
    round(avg(r.nu_nota_redacao) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_redacao,
    round(avg((((((r.nu_nota_cn + r.nu_nota_ch) + r.nu_nota_lc) + r.nu_nota_mt) + r.nu_nota_redacao) / 5.0)) FILTER (WHERE ((r.tp_presenca_cn = 1) AND (r.tp_presenca_ch = 1) AND (r.tp_presenca_lc = 1) AND (r.tp_presenca_mt = 1) AND (r.nu_nota_cn IS NOT NULL) AND (r.nu_nota_ch IS NOT NULL) AND (r.nu_nota_lc IS NOT NULL) AND (r.nu_nota_mt IS NOT NULL) AND (r.nu_nota_redacao IS NOT NULL))), 2) AS media_geral_5_areas
   FROM (public.fato_resultados_enem r
     LEFT JOIN public.dim_escolas e ON ((e.co_escola = r.co_escola)))
  WHERE (r.co_escola IS NOT NULL)
  GROUP BY r.co_escola, e.no_escola, r.no_municipio_escola, r.sg_uf_escola, r.tp_dependencia_adm_escola;


--
-- PostgreSQL database dump complete
--

\unrestrict FEnW3Pf54JSD358ziRsj7AgTJGzPmxDyfSGLMYSVLCagISkebUKz58MfoEJhEqn

