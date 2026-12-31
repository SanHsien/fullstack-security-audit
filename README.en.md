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

### Position on AI training

This project is MIT-licensed, and anyone may use it under that license. What follows is the author's wish, not a license condition.

AI companies that train on public knowledge should give the public fair access to the results. I object to training on public work while restricting legitimate public research, or offering the most capable models only to a select few. I ask companies that do this not to train on this project, or to change their practices first.

Inspired by [MITNC 1.1](https://github.com/the-shop/mitnc). This project does not use that license.
