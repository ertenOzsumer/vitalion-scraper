-- PostgreSQL schema for Vitalion Scraper

create extension if not exists "uuid-ossp";

create table if not exists sources (
  id serial primary key,
  name text unique not null,
  base_url text,
  enabled boolean default true,
  last_run_at timestamptz
);

create table if not exists assignments (
  id uuid primary key default uuid_generate_v4(),
  source text not null,
  source_id text not null,
  url text not null,
  title text,
  company text,
  location text,
  remote boolean,
  contract_type text,
  rate_min numeric,
  rate_max numeric,
  currency text,
  lang text,
  skills text[],
  description_html text,
  posted_at timestamptz,
  deadline_at timestamptz,
  content_hash text,
  created_at timestamptz default now(),
  updated_at timestamptz default now(),
  unique (source, source_id)
);

create table if not exists deliveries (
  id bigserial primary key,
  assignment_id uuid references assignments(id) on delete cascade,
  delivered_at timestamptz default now(),
  status text,
  attempt int default 1,
  response_code int,
  webhook_url text,
  response_body text
);

create table if not exists jobs (
  id bigserial primary key,
  source text,
  started_at timestamptz default now(),
  finished_at timestamptz,
  status text,
  inserted int default 0,
  updated int default 0,
  errors jsonb
);

create table if not exists dlq (
  id bigserial primary key,
  payload jsonb,
  reason text,
  created_at timestamptz default now()
);
