-- Low ticket: uma área do painel por oferta (entregáveis, anúncios, páginas, versões, custos, vendas e números do Meta).
-- Tudo só para admin (is_admin). Sem Realtime: a tela busca quando abre e quando você clica em atualizar.

create table if not exists public.lt_ofertas (
  id text primary key check (id ~ '^[a-z0-9-]+$'),
  nome text not null,
  status text not null default 'montando' check (status in ('ideia', 'montando', 'pronta', 'no_ar', 'pausada', 'encerrada')),
  pagina_url text,
  planos jsonb not null default '[]'::jsonb,      -- [{ nome, preco, checkout }]
  pixel_id text,
  meta_filtro text,                               -- trecho do nome da campanha no Meta (liga a campanha à oferta)
  verba_dia numeric(12,2),
  notas text,
  ordem int not null default 0,
  criado_em timestamptz not null default now(),
  atualizado_em timestamptz not null default now()
);

create table if not exists public.lt_itens (
  id uuid primary key default gen_random_uuid(),
  oferta text not null references public.lt_ofertas(id) on delete cascade,
  tipo text not null check (tipo in ('entregavel', 'anuncio', 'pagina', 'versao')),
  titulo text not null,
  status text not null default 'pronto',
  link text,
  detalhe text,
  dados jsonb not null default '{}'::jsonb,       -- anúncio: { formato, meta_nome } · versão: { commit }
  data date,
  ordem int not null default 0,
  criado_em timestamptz not null default now(),
  atualizado_em timestamptz not null default now()
);
create index if not exists lt_itens_oferta_tipo on public.lt_itens (oferta, tipo, ordem);

create table if not exists public.lt_custos (
  id uuid primary key default gen_random_uuid(),
  oferta text not null references public.lt_ofertas(id) on delete cascade,
  data date not null default current_date,
  categoria text not null default 'outro' check (categoria in ('ferramenta', 'producao', 'taxa', 'trafego', 'outro')),
  descricao text,
  valor numeric(12,2) not null check (valor >= 0),
  criado_em timestamptz not null default now()
);
create index if not exists lt_custos_oferta_data on public.lt_custos (oferta, data);

-- Vendas por dia (digitadas a partir da Kiwify; receita = o que a Kiwify mostra como seu)
create table if not exists public.lt_vendas_dia (
  oferta text not null references public.lt_ofertas(id) on delete cascade,
  dia date not null,
  vendas int not null default 0 check (vendas >= 0),
  receita numeric(12,2) not null default 0 check (receita >= 0),
  reembolsos int not null default 0 check (reembolsos >= 0),
  origem text not null default 'manual',
  atualizado_em timestamptz not null default now(),
  primary key (oferta, dia)
);

-- Números do Meta por anúncio e por dia (gravados pela função meta-ads)
create table if not exists public.lt_meta_dia (
  oferta text not null references public.lt_ofertas(id) on delete cascade,
  dia date not null,
  ad_id text not null,
  ad_nome text,
  conjunto text,
  campanha text,
  gasto numeric(12,2) not null default 0,
  impressoes int not null default 0,
  cliques int not null default 0,
  lp_views int not null default 0,
  checkouts int not null default 0,
  compras int not null default 0,
  valor_compras numeric(12,2) not null default 0,
  atualizado_em timestamptz not null default now(),
  primary key (oferta, dia, ad_id)
);

do $$
declare t text;
begin
  foreach t in array array['lt_ofertas', 'lt_itens', 'lt_custos', 'lt_vendas_dia', 'lt_meta_dia'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('drop policy if exists dono on public.%I', t);
    execute format('create policy dono on public.%I for all using (public.is_admin()) with check (public.is_admin())', t);
  end loop;
end $$;

-- Frentes: o mapa geral do Ecoom. Uma linha por forma de renda, agrupada por setor, com status, prova e próximo passo.
create table if not exists public.frentes (
  id text primary key check (id ~ '^[a-z0-9-]+$'),
  setor text not null check (setor in ('conteudo', 'ofertas', 'servicos', 'afiliados', 'trafego')),
  nome text not null,
  como_ganha text,
  status text not null default 'fila' check (status in ('rendendo', 'rodando', 'montando', 'fila', 'travada', 'pausada', 'descartada')),
  prova text,
  fonte text,
  proximo text,
  aba text,                                       -- id da aba do painel que abre essa frente
  prioridade int not null default 50,             -- menor = mais importante
  criado_em timestamptz not null default now(),
  atualizado_em timestamptz not null default now()
);
alter table public.frentes enable row level security;
drop policy if exists dono on public.frentes;
create policy dono on public.frentes for all using (public.is_admin()) with check (public.is_admin());
