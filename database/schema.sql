-- Minimum Supabase schema required by KalaSetu account registration,
-- email verification, and login. The Flask backend uses the service-role key;
-- never expose that key to browser code.

create table if not exists public.accounts (
    id uuid primary key default gen_random_uuid(),
    name text not null,
    email text not null unique,
    password_hash text not null,
    account_type text not null check (account_type in ('buyer', 'artisan')),
    preferred_language text not null default 'English',
    email_verified boolean not null default false,
    created_at timestamptz not null default now()
);

create table if not exists public.email_verification_otps (
    id uuid primary key default gen_random_uuid(),
    account_id uuid not null references public.accounts(id) on delete cascade,
    otp_hash text not null,
    expires_at timestamptz not null,
    attempts integer not null default 0 check (attempts >= 0),
    used boolean not null default false,
    created_at timestamptz not null default now()
);

create index if not exists email_verification_otps_account_created_idx
    on public.email_verification_otps (account_id, created_at desc);

-- Browser clients must use Flask routes; they do not access these tables
-- directly. The backend's service-role key bypasses row-level security.
alter table public.accounts enable row level security;
alter table public.email_verification_otps enable row level security;
