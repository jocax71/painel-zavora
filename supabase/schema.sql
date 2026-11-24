-- Painel Zavora: uma tabela de documentos por dono, protegida por RLS.
-- Rode uma vez no SQL Editor do Supabase.

create table if not exists public.docs (
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  coll text not null check (coll in ('accounts', 'products', 'sales', 'settings')),
  id text not null check (char_length(id) between 1 and 200),
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (owner, coll, id)
);

alter table public.docs enable row level security;

drop policy if exists "dono lê" on public.docs;
drop policy if exists "dono cria" on public.docs;
drop policy if exists "dono altera" on public.docs;
drop policy if exists "dono apaga" on public.docs;

create policy "dono lê" on public.docs for select to authenticated using (owner = (select auth.uid()));
create policy "dono cria" on public.docs for insert to authenticated with check (owner = (select auth.uid()));
create policy "dono altera" on public.docs for update to authenticated using (owner = (select auth.uid())) with check (owner = (select auth.uid()));
create policy "dono apaga" on public.docs for delete to authenticated using (owner = (select auth.uid()));

revoke all on public.docs from anon;
grant select, insert, update, delete on public.docs to authenticated;
