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
| [danaco-code-cli](https://github.com/DanacoOfficial/danaco-code-cli) | Danaco Code CLI: The command-line application and SDK of the Danaco Agent runtime for Linux and Windows. Product page; source code is private. | — | 1 |
| [danaco-code-mcp](https://github.com/DanacoOfficial/danaco-code-mcp) | Danaco Code MCP: The Danaco MCP tool package for Danaco Code CLI: one MCP server with tools for files, shell, web, tasks, agents and programs. Product page; source code is private. | — | 1 |
| [danaco-api-gateway](https://github.com/DanacoOfficial/danaco-api-gateway) | Danaco API Gateway: The service gateway of Danaco Code: Danaco account sign-in, model provider keys and routing to backend services. Product page; source code is private. | — | 1 |
| [danaco-nurt](https://github.com/DanacoOfficial/danaco-nurt) | Danaco Nurt: a command shell and language where every change can be undone. | Rust, Python, Shell | 4,333 |
| [danaco-console](https://github.com/DanacoOfficial/danaco-console) | Danaco Console: A desktop application for working with AI models: a Go core, a TypeScript interface and a Tauri 2 shell. Product page; source code is private. | — | 1 |
| [danaco-programs](https://github.com/DanacoOfficial/danaco-programs) | Danaco Programs: The catalogue of programs available on Danaco servers: registry, skills and commands. Product page; source code is private. | — | 1 |

#### Application platforms

Multi-application platforms with shared identity, mail, browser, voice and assistant services, delivered as polyglot monorepositories.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-nexus-1.0](https://github.com/DanacoOfficial/danaco-nexus-1.0) | Danaco Nexus 1.0: The first generation of the Danaco Nexus product family: an AI work assistant, accounts and payments, e-mail and a browser with synchronisation. Product page; source code is private. | — | 1 |
| [danaco-nexus-2.0](https://github.com/DanacoOfficial/danaco-nexus-2.0) | Danaco Nexus 2.0: The second generation of the Danaco Nexus platform: one account for chat with AI, cloud storage, AI studios and the Nexus One browser. Product page; source code is private. | — | 1 |
| [danaco-nexus-pulse](https://github.com/DanacoOfficial/danaco-nexus-pulse) | Nexus Pulse: voice AI assistant with a live voice-reactive interface. Product page; source code is private. | — | 1 |
| [danaco-mail](https://github.com/DanacoOfficial/danaco-mail) | Danaco Mail: E-mail for companies: mail core, group features and a web client. Product page; source code is private. | — | 1 |
| [danaco-lynx](https://github.com/DanacoOfficial/danaco-lynx) | Danaco Lynx: A company web browser on the Chromium engine with a built-in Danaco AI assistant. Product page; source code is private. | — | 1 |
| [danaco-aio](https://github.com/DanacoOfficial/danaco-aio) | Danaco AiO: An operating platform that brings communication, work, entertainment and tools into one shell. Product page; source code is private. | — | 1 |
| [danaco-too](https://github.com/DanacoOfficial/danaco-too) | Danaco Too: A personal AI assistant with apps for Android and Windows, a browser extension and a secure core. Product page; source code is private. | — | 1 |

#### Legal technology

Versioned Polish law corpus with retrieval-augmented search, legal reasoning engine with source attribution and the e-Kancelaria law-firm application.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-lex](https://github.com/DanacoOfficial/danaco-lex) | Danaco LEX: A database of Polish law: versioned legal acts, case law and commentaries, searchable by meaning. Product page; source code is private. | — | 1 |
| [danaco-lex-instytucje](https://github.com/DanacoOfficial/danaco-lex-instytucje) | Danaco LEX Institutions: A database of Polish public institutions assembled from public registers, with search and an API. Product page; source code is private. | — | 1 |
| [danaco-core](https://github.com/DanacoOfficial/danaco-core) | Danaco Core: The legal AI core of Danaco: the LexAI Pro analysis server, MCP bridges, a PDF generator and an assistant. Product page; source code is private. | — | 1 |
| [danaco-e-kancelaria](https://github.com/DanacoOfficial/danaco-e-kancelaria) | e-kancelaria.app: An online legal office: case wizard, AI legal analysis based on Polish law and ready documents in PDF. Product page; source code is private. | — | 1 |

#### Infrastructure, quality and operations

Server configuration as code, release tooling, diagnostics, standards enforcement and the repository template every project is created from.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| danaco-config <sub>private</sub> | Danaco Config: single source of the Danaco server configuration — server management, Code CLI profiles, accounts and system prompts. | Python, Shell, C++ | 3,059 |
| [danaco-diagnostic](https://github.com/DanacoOfficial/danaco-diagnostic) | Danaco Diagnostic: Server diagnostics: resources, services, backups, scheduled tasks and alerts on one page. Product page; source code is private. | — | 1 |
| [danaco-standards-monitor](https://github.com/DanacoOfficial/danaco-standards-monitor) | Danaco Standards Monitor: One program that checks standards, quality and compliance of AI agents and servers. Product page; source code is private. | — | 1 |
| [danaco-pilot](https://github.com/DanacoOfficial/danaco-pilot) | Danaco Pilot: The e-Administrator: an AI office administrator with an office hub, document scanning and a mobile app. Product page; source code is private. | — | 1 |
| [danaco-repository-template](https://github.com/DanacoOfficial/danaco-repository-template) | Danaco repository template: documents, hooks and working rules; projects are created with the GitRepository tool. | Python, Shell | 13 |

#### Corporate

Websites and organization-wide community health files.

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| [danaco-group](https://github.com/DanacoOfficial/danaco-group) | Danaco Group: website of Danaco Group (monorepository). | HTML, CSS, JavaScript | 28 |
| [.github](https://github.com/DanacoOfficial/.github) | Danaco Official organization profile and default community health files: security policy, contribution guide, code of conduct, support, issue and pull request templates. | — | 20 |

#### Other

| Repository | Scope | Stack | Commits |
|---|---|---|--:|
| danaco-aio-src <sub>private</sub> | Danaco AiO: multi-tenant operating platform for communication, work and tools — NestJS, React, Electron. | TypeScript, CSS, Shell | 25 |
| danaco-api-gateway-src <sub>private</sub> | Danaco API Gateway: service gateway of Danaco Code — account sign-in, model provider keys and routing to backend services. | TypeScript, Python, Shell | 36 |
| danaco-code-cli-src <sub>private</sub> | Danaco Code CLI: command-line application and software development kit of the Danaco Agent runtime for Linux and Windows. Models, endpoints and paths are configured through environment variables. | Python, Shell | 1 |
| danaco-code-mcp-src <sub>private</sub> | Danaco Code MCP: single MCP server with grouped native tools, project verification engine and repository provisioning. | Python, Shell, TypeScript | 601 |
| danaco-console-src <sub>private</sub> | Danaco Console: desktop application for parallel work with several AI models — Go core, TypeScript interface, Tauri 2 shell. | Go, HTML, TypeScript | 4,376 |
| danaco-core-src <sub>private</sub> | Danaco Core: legal reasoning engine with source attribution, MCP bridges, document generation and the LEX database engine. | Python, HTML, CSS | 58 |
| danaco-diagnostic-src <sub>private</sub> | Danaco Diagnostic: server diagnostics — resources, services, backups, scheduled tasks and alerts. | Python, JavaScript, CSS | 1,670 |
| danaco-e-kancelaria-src <sub>private</sub> | Danaco e-Kancelaria: application for law firms (e-kancelaria.app) — Next.js website, Cloudflare Worker and the Danaco Core legal reasoning engine. | TypeScript, HTML, Python | 747 |
| [danaco-hotels](https://github.com/DanacoOfficial/danaco-hotels) | Danaco Hotels: hotel platform for Imperis Hotels — brand website, direct booking, property management, channel manager, CRM and a guest app for Android, in Polish, English and German. Product page; source code is private. | Python, Shell | 13 |
| danaco-hotels-src <sub>private</sub> | Danaco Hotels: hotel platform monorepository for Imperis Hotels — brand website and booking engine, property management system, channel manager, CRM, guest Android app, AI concierge and design system. | TypeScript, Python, Shell | 58 |
| danaco-lex-instytucje-src <sub>private</sub> | Danaco LEX Institutions: database of Polish public institutions — sources, assembly, search and production service. | Python, HTML, Shell | 366 |
| danaco-lex-src <sub>private</sub> | Danaco LEX: versioned corpus of Polish legal acts, case law and commentaries with retrieval-augmented search. | Python, TypeScript, CSS | 574 |
| danaco-lynx-src <sub>private</sub> | Danaco Lynx: browser application with its AI service (monorepository). | JavaScript, Python, HTML | 220 |
| danaco-mail-src <sub>private</sub> | Danaco Mail: mail application — core, group features and web client (monorepository). | TypeScript, CSS, JavaScript | 59 |
| danaco-nexus-1.0-src <sub>private</sub> | Danaco Nexus 1.0: application platform monorepository — Nexus One browser, Nexus Mail, Nexus Home identity service, cloud storage and shared platform. | TypeScript, Python, JavaScript | 6,345 |
| danaco-nexus-2.0-src <sub>private</sub> | Danaco Nexus 2.0: application platform monorepository — applications, platform services, interface contracts and end-to-end tests. | Python, TypeScript, JavaScript | 773 |
| danaco-nexus-pulse-src <sub>private</sub> | Danaco Nexus Pulse: real-time voice AI assistant with voice-reactive animation, voice and text conversations and internet access. | TypeScript, Python, Shell | 112 |
| danaco-pilot-src <sub>private</sub> | Danaco Pilot: core of the e-Administrator with its skills for server administration. | JavaScript, Python, HTML | 160 |
| danaco-programs-src <sub>private</sub> | Danaco Programs: catalog of the programs available to agents on Danaco servers — registry, skills and commands. | Python, Shell, JavaScript | 931 |
| danaco-standards-monitor-src <sub>private</sub> | Danaco Standards Monitor: compliance monitor for the engineering standards of Danaco agents and servers. | Go | 77 |
| danaco-too-src <sub>private</sub> | Danaco Too: personal assistant for Android, Windows and the browser with a shared core. | Python, Kotlin, TypeScript | 305 |

<sub>Generated 2026-12-22 from the GitHub API by `.github/scripts/profile_stats.py`; private repositories are listed by name and scope only.</sub>

<!-- profile-stats:end -->

## Contact

Business and investor relations: [www.danaco-group.pl](https://www.danaco-group.pl) · technology and support:
support@danaco-group.pl

---

<sub>© 2026 Danaco Holding Group Sp. z o.o.</sub>
