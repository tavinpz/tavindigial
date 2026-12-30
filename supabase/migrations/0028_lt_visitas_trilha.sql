-- Low ticket: ordem dos cliques de cada visita. Cada item é [nome do botão, segundo da visita].
-- Os nomes vêm do atributo data-b de cada botão da página (ex.: topo-teste, direto-basico, planos-completo).
alter table public.lt_visitas add column if not exists trilha jsonb not null default '[]'::jsonb;
