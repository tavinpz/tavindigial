-- Low ticket: comportamento de cada visita na página de vendas (sem dado pessoal).
-- Uma linha por visita. A página manda um resumo (tempo, rolagem, seções vistas, cliques) e a função lt-visita grava.
-- Só admin lê (is_admin). Quem grava é a função, com a chave de serviço.
create table if not exists public.lt_visitas (
  sid uuid primary key,
  oferta text not null references public.lt_ofertas(id) on delete cascade,
  pagina text,
  criado_em timestamptz not null default now(),
  atualizado_em timestamptz not null default now(),
  utm_source text,
  utm_medium text,
  utm_campaign text,
  utm_content text,
  veio_de_anuncio boolean not null default false,
  referencia text,
  dispositivo text,
  largura int,
  altura int,
  tempo_s int not null default 0,
  rolagem int not null default 0,
  secoes jsonb not null default '[]'::jsonb,
  ultima_secao text,
  cliques jsonb not null default '{}'::jsonb,
  usou_teste boolean not null default false,
  foi_checkout text,
  interno boolean not null default false,
  ua text
);
create index if not exists lt_visitas_oferta_dia on public.lt_visitas (oferta, criado_em desc);
alter table public.lt_visitas enable row level security;
drop policy if exists dono on public.lt_visitas;
create policy dono on public.lt_visitas for all using (public.is_admin()) with check (public.is_admin());
