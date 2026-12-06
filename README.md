<!-- Copyright (c) 2026 Danaco Official | Danaco Holding Group Sp. z o.o. All rights reserved. -->
<!-- Use is subject to license terms: see the LICENSE file or https://www.danaco-group.pl -->
<!-- https://github.com/DanacoOfficial | support@danaco-group.pl -->
<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner.png" alt="Dariusz Naharnowicz, founder and lead engineer of Danaco Group: programming languages, AI agent runtimes, legal-tech and platforms" width="100%">
</picture>

**Founder and President of Danaco Group · Lead engineer of [Danaco Official](https://github.com/DanacoOfficial)**

[www.danaco-group.pl](https://www.danaco-group.pl) · Cieszyn, Poland · Tallinn, Estonia

</div>

---

## Profile

I lead the engineering of Danaco Group and write a substantial part of its code. The work spans programming-language
and shell design, AI agent runtimes, developer tooling, legal information systems and multi-application platforms,
from architecture and contracts to release engineering and server operations. Every product is developed in the
[Danaco Official](https://github.com/DanacoOfficial) organization under one engineering standard; the repository
catalog below is generated daily from that organization.

The principle that governs the products comes from legal technology: **the human decides, the system supports**.
AI agents perform the work; decisions, approvals and accountability remain with people.

## Engineering domains

| Domain | Scope of work |
|---|---|
| **Languages and shells** | [Danaco Nurt](https://github.com/DanacoOfficial/danaco-nurt): a typed, pipeline-oriented command language and shell in Rust in which every change is journaled and can be undone; the `nurt-lib` library with a C interface and bindings for Go, Python, Node.js, Java and .NET. |
| **AI agent runtime** | Danaco Code: terminal application and SDK for autonomous agents, a single MCP server with grouped native tools, local virtual machines, a model gateway with account sign-in, and a verification engine that reports defects with file, line and column. |
| **Application platforms** | Danaco Nexus 1.0 and 2.0: polyglot monorepositories (TypeScript, Python, C++) with an OIDC identity service, mail, a Chromium-based browser, cloud storage, shared contracts and end-to-end test suites; Nexus Pulse, a real-time voice assistant. |
| **Legal technology** | Danaco LEX: a versioned corpus of Polish legal acts, case law and commentaries with retrieval-augmented search; Danaco Core: a legal reasoning engine that cites the source of every conclusion; [e-Kancelaria](https://e-kancelaria.app) for law firms. |
| **Release engineering and operations** | Immutable releases built only from pushed commits, staging and production promotion without rebuilds, one-step rollback, retention policies, configuration of the servers as code, diagnostics and standards monitoring. |

## Engineering practice

| Area | Practice |
|---|---|
| Repository layout | One repository per product, monorepository layout by profile (`apps/`, `services/`, `packages/`, `contracts/`, `deploy/`, `tests/`, `docs/`) |
| Change flow | Trunk-based development, short-lived branches, pull requests merged only through a merge queue |
| Commits and versions | Conventional Commits 1.0.0 with DCO sign-off, Semantic Versioning 2.0.0, changelog per release |
| Verification | Own verification infrastructure instead of hosted CI: verification engine before every push and merge, contract tests, integration and end-to-end suites, secret scanning in history |
| Security | Dependabot in every repository; secret scanning with push protection in public repositories; private vulnerability reporting |

## Engineering at a glance

<!-- profile-stats:start -->

<img src="assets/metrics.svg" alt="Engineering metrics" width="100%">

**Languages by code size across the organization**

<img src="assets/languages.svg" alt="Languages by code size" width="100%">

### Repository catalog

#### Developer platform and AI agent runtime

Agent runtime, terminal application, MCP tool server, model gateway, a journaled command shell and the program catalog used by agents in production.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-code-cli](https://github.com/DanacoOfficial/danaco-code-cli) | Danaco Code: terminal application of the Danaco agent — sectors, architecture, build and product tests. | TypeScript, Python, Shell | 589 |
| [danaco-code-mcp](https://github.com/DanacoOfficial/danaco-code-mcp) | danaco-code-mcp: Danaco MCP tool package for Danaco Code CLI — shared core and a single Danaco MCP server. | Python, Shell, TypeScript | 499 |
| [danaco-api-gateway](https://github.com/DanacoOfficial/danaco-api-gateway) | Danaco API Gateway: service gateway of Danaco Code — Danaco account sign-in, model provider keys and routing to backend services. | TypeScript, Python, Shell | 30 |
| [danaco-nurt](https://github.com/DanacoOfficial/danaco-nurt) | Danaco Nurt: a command shell and language where every change can be undone. | Rust, JavaScript, Python | 2,830 |
| [danaco-console](https://github.com/DanacoOfficial/danaco-console) | Danaco Console: hybrid application for working with AI models — Go core, TypeScript interface, Tauri 2 shell. | Go, HTML, TypeScript | 4,374 |
| [danaco-programs](https://github.com/DanacoOfficial/danaco-programs) | Danaco Programs: catalog of programs of the Danaco servers — registry, skills and commands (without the programs themselves). | Python, Shell, JavaScript | 886 |

#### Application platforms

Multi-application platforms with shared identity, mail, browser, voice and assistant services, delivered as polyglot monorepositories.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-nexus-1.0](https://github.com/DanacoOfficial/danaco-nexus-1.0) | Danaco Nexus 1.0: main repository of the project — Nexus, Nexus One, Nexus Mail, Nexus Home and the platform. | TypeScript, Python, JavaScript | 6,328 |
| [danaco-nexus-2.0](https://github.com/DanacoOfficial/danaco-nexus-2.0) | Danaco Nexus 2.0: main repository of the project — Nexus 2.0 applications, platform, contracts, end-to-end tests and documentation. | Python, TypeScript, JavaScript | 653 |
| [danaco-nexus-pulse](https://github.com/DanacoOfficial/danaco-nexus-pulse) | Danaco Nexus Pulse: voice AI assistant with a live voice-reactive animation, real-time voice and text conversations and internet access. | TypeScript, Python, Shell | 106 |
| [danaco-mail](https://github.com/DanacoOfficial/danaco-mail) | Danaco Mail: mail application — core, group and web client (monorepo). | TypeScript, CSS, JavaScript | 55 |
| [danaco-lynx](https://github.com/DanacoOfficial/danaco-lynx) | Danaco Lynx: browser application and its AI service (monorepo). | JavaScript, Python, HTML | 216 |
| [danaco-aio](https://github.com/DanacoOfficial/danaco-aio) | Danaco AiO: Danaco operating platform — communication, work, entertainment and tools in one shell (multi-tenant SaaS, NestJS, React, Electron). | TypeScript, CSS, Shell | 21 |
| [danaco-too](https://github.com/DanacoOfficial/danaco-too) | Danaco Too: personal assistant of Danaco Official — Android, Windows, browser extension and core. | Python, Kotlin, TypeScript | 252 |

#### Legal technology

Versioned Polish law corpus with retrieval-augmented search, legal reasoning engine with source attribution and the e-Kancelaria law-firm application.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-lex](https://github.com/DanacoOfficial/danaco-lex) | Danaco LEX: Polish law database — versioned legal acts, case law and commentaries as a RAG search engine. | Python, TypeScript, CSS | 570 |
| [danaco-lex-instytucje](https://github.com/DanacoOfficial/danaco-lex-instytucje) | Danaco LEX Institutions: database of Polish public institutions — sources, assembly, search and production service (code only). | Python, HTML, Shell | 364 |
| [danaco-core](https://github.com/DanacoOfficial/danaco-core) | Danaco Core: LexAI Pro MCP server, MCP bridges, PDF generator, assistant and the LEX database engine (monorepo). | Python, HTML, CSS | 56 |
| [danaco-e-kancelaria](https://github.com/DanacoOfficial/danaco-e-kancelaria) | Danaco e-Kancelaria: the e-kancelaria.app application — Next.js website, Cloudflare Worker, Danaco Core LexAI Pro engine and infrastructure. | TypeScript, HTML, Python | 745 |

#### Infrastructure, quality and operations

Server configuration as code, release tooling, diagnostics, standards enforcement and the repository template every project is created from.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| danaco-config <sub>private</sub> | Danaco Config: single source of the Danaco server configuration — server management, Code CLI profiles, accounts and system prompts. | Python, Shell, C++ | 2,673 |
| [danaco-diagnostic](https://github.com/DanacoOfficial/danaco-diagnostic) | Danaco Diagnostic: Danaco server diagnostics — resources, services, backups, scheduled tasks and alerts on the diagnostics page. | Python, JavaScript, CSS | 1,648 |
| [danaco-standards-monitor](https://github.com/DanacoOfficial/danaco-standards-monitor) | Danaco Standards Monitor: one program checking standards, quality and compliance of Danaco agents and servers. | Go | 75 |
| [danaco-pilot](https://github.com/DanacoOfficial/danaco-pilot) | Danaco Pilot: core of the e-Administrator (eadmin-core) with its skills — mirror of the danaco-server production setup. | JavaScript, Python, HTML | 144 |
| [danaco-repository-template](https://github.com/DanacoOfficial/danaco-repository-template) | Danaco repository template: documents, workflows, hooks and working rules; projects are created with the GitRepositoryCreate tool. | Python, Shell | 9 |

#### Corporate

Websites and organization-wide community health files.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-group](https://github.com/DanacoOfficial/danaco-group) | Danaco Group: the Danaco Group website (monorepo). | HTML, CSS, JavaScript | 24 |
| [.github](https://github.com/DanacoOfficial/.github) | Danaco Official organization profile and default community health files: SECURITY, CONTRIBUTING, CODE_OF_CONDUCT, SUPPORT, issue and pull request templates. | — | 16 |

<sub>Generated 2026-12-06 from the GitHub API by `.github/scripts/profile_stats.py`; private repositories are listed by name and scope only.</sub>

<!-- profile-stats:end -->

## Contact

Business and investor relations: [www.danaco-group.pl](https://www.danaco-group.pl) · technology and support:
support@danaco-group.pl

---

<sub>© 2026 Danaco Holding Group Sp. z o.o.</sub>
