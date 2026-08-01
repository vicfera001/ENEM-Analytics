--
-- PostgreSQL database dump
--

\restrict OI1Gyawkcc97fab1m2IWYGxr6LvE0lcR6NlO0JomlktJ0FboIu18rbJYGPGc3HS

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
-- Name: vw_ranking_escolas_publicas; Type: VIEW; Schema: public; Owner: -
--

CREATE VIEW public.vw_ranking_escolas_publicas AS
 SELECT row_number() OVER (ORDER BY vw_estatisticas_escolas.media_geral_5_areas DESC, vw_estatisticas_escolas.qt_resultados_completos DESC) AS posicao_geral,
    vw_estatisticas_escolas.co_escola,
    vw_estatisticas_escolas.no_escola,
    vw_estatisticas_escolas.no_municipio_escola,
    vw_estatisticas_escolas.sg_uf_escola,
    vw_estatisticas_escolas.tp_dependencia_adm_escola,
    vw_estatisticas_escolas.qt_registros,
    vw_estatisticas_escolas.qt_resultados_completos,
    vw_estatisticas_escolas.media_cn,
    vw_estatisticas_escolas.media_ch,
    vw_estatisticas_escolas.media_lc,
    vw_estatisticas_escolas.media_mt,
    vw_estatisticas_escolas.media_redacao,
    vw_estatisticas_escolas.media_geral_5_areas,
    rank() OVER (ORDER BY vw_estatisticas_escolas.media_mt DESC) AS posicao_mt,
    rank() OVER (ORDER BY vw_estatisticas_escolas.media_redacao DESC) AS posicao_redacao,
    rank() OVER (ORDER BY vw_estatisticas_escolas.media_cn DESC) AS posicao_cn,
    rank() OVER (ORDER BY vw_estatisticas_escolas.media_ch DESC) AS posicao_ch,
    rank() OVER (ORDER BY vw_estatisticas_escolas.media_lc DESC) AS posicao_lc
   FROM public.vw_estatisticas_escolas
  WHERE (vw_estatisticas_escolas.tp_dependencia_adm_escola = ANY (ARRAY[1, 2, 3]));


--
-- PostgreSQL database dump complete
--

\unrestrict OI1Gyawkcc97fab1m2IWYGxr6LvE0lcR6NlO0JomlktJ0FboIu18rbJYGPGc3HS

