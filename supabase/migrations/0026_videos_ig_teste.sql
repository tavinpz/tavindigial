-- Reel de teste (trial reel) no Instagram: publicar-reels manda trial_params só quando ig_teste = true
alter table public.videos add column if not exists ig_teste boolean not null default false;
