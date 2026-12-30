# Fullstack Security Audit

[繁體中文](README.md) | English

A zero-dependency, pure Python stdlib CLI for pre-launch security and architecture checks on fullstack web applications. Runs offline on Windows 11, Linux, and macOS.

## Checks

1. **`.gitignore` secrets protection**: Evaluates rules in Git order (including negation `!`, leading `/`, `**/`, and UTF-8 BOM) to verify `.env` and `.env.local` are ignored.
2. **`.env.example` secret scan**: Flags live Stripe, Supabase, GitHub, AWS, Anthropic, OpenAI, Slack, Google OAuth tokens, and PEM private keys.
3. **Client Component secret leakage**: Scans `"use client"` files (`.js/.jsx/.ts/.tsx/.mjs/.cjs/.mts/.cts`) for server-only environment variable names.
4. **SQL Migration RLS check**: Verifies newly created SQL tables enable Row Level Security.
5. **Cloudflare Wrangler & `.dev.vars` guard**: Parses JSON/JSONC/TOML configs recursively, flags plaintext secrets and embedded credential URLs, and verifies `.dev.vars*` ignore status via `git check-ignore`.

## Usage

```powershell
python tools/audit_fullstack_security.py --target C:\path\to\project
python tools/audit_fullstack_security.py --target C:\path\to\project --json
```

## Verification

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python -m ruff check tools tests
```

## License

MIT — see [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md).
