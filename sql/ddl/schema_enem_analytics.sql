--
-- PostgreSQL database dump
--

\restrict dedLdNVlCGDNLipvGRGt8c1cq38OcqfymDHB1cUz0XTUGGNrahCqjdM7KDoHzGr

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: dim_escolas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_escolas (
    co_escola bigint NOT NULL,
    no_escola text,
    no_municipio text NOT NULL,
    sg_uf character(2) NOT NULL,
    tp_dependencia_adm smallint,
    tp_localizacao smallint,
    tp_situacao_funcionamento smallint
);


--
-- Name: fato_resultados_enem; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.fato_resultados_enem (
    nu_sequencial bigint NOT NULL,
    nu_ano smallint NOT NULL,
    co_escola bigint,
    co_municipio_escola integer,
    no_municipio_escola text,
    co_uf_escola integer,
    sg_uf_escola character(2),
    tp_dependencia_adm_escola smallint,
    tp_localizacao_escola smallint,
    tp_situacao_funcionamento_escola smallint,
    tp_presenca_cn smallint,
    tp_presenca_ch smallint,
    tp_presenca_lc smallint,
    tp_presenca_mt smallint,
    nu_nota_cn numeric(7,2),
    nu_nota_ch numeric(7,2),
    nu_nota_lc numeric(7,2),
    nu_nota_mt numeric(7,2),
    nu_nota_redacao numeric(7,2)
);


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
-- Name: dim_escolas dim_escolas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_escolas
    ADD CONSTRAINT dim_escolas_pkey PRIMARY KEY (co_escola);


--
-- Name: fato_resultados_enem fato_resultados_enem_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fato_resultados_enem
    ADD CONSTRAINT fato_resultados_enem_pkey PRIMARY KEY (nu_sequencial);


--
-- Name: idx_resultados_ano; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_resultados_ano ON public.fato_resultados_enem USING btree (nu_ano);


--
-- Name: idx_resultados_co_escola; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_resultados_co_escola ON public.fato_resultados_enem USING btree (co_escola);


--
-- Name: idx_resultados_municipio; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_resultados_municipio ON public.fato_resultados_enem USING btree (co_municipio_escola);


--
-- Name: fato_resultados_enem fk_resultado_escola; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fato_resultados_enem
    ADD CONSTRAINT fk_resultado_escola FOREIGN KEY (co_escola) REFERENCES public.dim_escolas(co_escola);


--
-- PostgreSQL database dump complete
--

\unrestrict dedLdNVlCGDNLipvGRGt8c1cq38OcqfymDHB1cUz0XTUGGNrahCqjdM7KDoHzGr

