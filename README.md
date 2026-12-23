<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/branding/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/branding/hero-light.svg" />
    <img alt="Neeraj Jayaswal — AI/ML & Software Engineer" src="./assets/branding/hero-dark.svg" width="100%" />
  </picture>
</div>

<br />

<p align="center">
  I'm Neeraj, a B.Tech student at NIT Jalandhar building AI-powered developer tools, full-stack applications, and computational biology software. My work focuses on reliable AI systems, automated verification, and practical machine learning.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/neeraj-jayaswal-62640a290">LinkedIn</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://leetcode.com/u/55NJ555/">LeetCode</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="mailto:njayaswal46@gmail.com">Email</a>
</p>

<br />

## Flagship Project

### RepoMedic — Autonomous Python Bug Reproduction & Patch Verification Engine

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/projects/repomedic-architecture-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/projects/repomedic-architecture-light.svg" />
  <img alt="RepoMedic 6-Stage Verification Architecture" src="./assets/projects/repomedic-architecture-dark.svg" width="100%" />
</picture>

<br />

RepoMedic turns a Python bug report into a reproducible failing test, a surgical `git diff`, and a sealed verification bundle before any patch is surfaced for review. Rather than trusting plausible text edits, a cyclic **LangGraph** state machine pairs **Tree-sitter AST + BM25** localization (`8,000`-token budget) with five typed **FastMCP** (`stdio`) tools and executes untrusted code inside ephemeral, air-gapped **Docker** containers (`--network none`, `uid=1000`, read-only rootfs, `1 vCPU`, `2 GiB RAM`, `45s` timeout). Every candidate patch must pass clean-container **execution replay** against immutable `tests/` guardrails; SWE-bench Lite evaluation is next on the roadmap.

`Python` · `LangGraph` · `FastMCP` · `Tree-sitter` · `Docker` · `Next.js 15`

**[Repository](https://github.com/NJ555/RepoMedic)** &nbsp;·&nbsp; **[Live Demo](https://repomedic-three.vercel.app)**

<br />

## Selected Engineering Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/NJ555/WorkCompiler">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/projects/workcompiler-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/projects/workcompiler-light.svg" />
          <img alt="WorkCompiler — Deterministic Workflow Compiler" src="./assets/projects/workcompiler-dark.svg" width="100%" />
        </picture>
      </a>
      <h4>WorkCompiler</h4>
      <p>Local-first deterministic workflow compiler that turns browser-to-Excel demonstrations into inspectable, SHA-256-hashed contracts running with zero runtime LLM calls.</p>
      <p><sub><strong>Stack:</strong> Python · FastAPI · Playwright</sub><br />
      <sub><strong>Architecture:</strong> Kahn-validated 7-node WIR v3.1 DAG with decoupled <code>E1</code>–<code>E3</code> verification and Platt-calibrated local UI drift matching (0% false-match on a 120-case CPU benchmark).</sub></p>
      <p><a href="https://github.com/NJ555/WorkCompiler"><strong>Repository</strong></a> &nbsp;·&nbsp; <a href="https://workcompiler.vercel.app"><strong>Live Demo</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/NJ555/evo2-variant-analyzer">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/projects/evo2-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/projects/evo2-light.svg" />
          <img alt="Evo2 Variant Analyzer" src="./assets/projects/evo2-dark.svg" width="100%" />
        </picture>
      </a>
      <h4>Evo2 Variant Analyzer</h4>
      <p>Full-stack genomics web application for exploring genes and scoring single nucleotide variants (SNVs) with the Evo2 DNA language model.</p>
      <p><sub><strong>Stack:</strong> Next.js · FastAPI · Modal</sub><br />
      <sub><strong>Architecture:</strong> Serverless <code>evo2_7b</code> inference on Modal H100 GPUs paired with UCSC Genome Browser, NCBI E-utilities, and ClinVar delta-likelihood comparison (research preview, not diagnostic).</sub></p>
      <p><a href="https://github.com/NJ555/evo2-variant-analyzer"><strong>Repository</strong></a> &nbsp;·&nbsp; <a href="https://evo2-variant-analyzer-liart.vercel.app/"><strong>Live Demo</strong></a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/NJ555/CodeX">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/projects/codex-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/projects/codex-light.svg" />
          <img alt="CodeX — Online Code Editor" src="./assets/projects/codex-dark.svg" width="100%" />
        </picture>
      </a>
      <h4>CodeX</h4>
      <p>Collaborative online code editor for running code across 10 languages, sharing snippets, and tracking execution history in the browser.</p>
      <p><sub><strong>Stack:</strong> Next.js 15 · Convex · TypeScript</sub><br />
      <sub><strong>Architecture:</strong> Real-time Convex persistence with Clerk authentication, 5 customizable editor themes, community snippet comments, and LemonSqueezy plan webhooks.</sub></p>
      <p><a href="https://github.com/NJ555/CodeX"><strong>Repository</strong></a> &nbsp;·&nbsp; <a href="https://codex-5.vercel.app/"><strong>Live Demo</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/NJ555/EnzyStab">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="./assets/projects/enzystab-dark.svg" />
          <source media="(prefers-color-scheme: light)" srcset="./assets/projects/enzystab-light.svg" />
          <img alt="EnzyStab — Enzyme Mutation Stability Workbench" src="./assets/projects/enzystab-dark.svg" width="100%" />
        </picture>
      </a>
      <h4>EnzyStab</h4>
      <p>Leakage-controlled scientific workbench for ranking enzyme point mutations (<code>ΔΔG</code>) alongside active-site, cofactor, and interface risks.</p>
      <p><sub><strong>Stack:</strong> Python · PyTorch · FastAPI</sub><br />
      <sub><strong>Architecture:</strong> Isolated SPURS and ThermoMPNN subprocesses evaluated on 2,092 mutations across 85 MMseqs2 30%-identity clusters, paired with Biotite reconciliation and Mol* 4.10 3D views (stability ≠ activity).</sub></p>
      <p><a href="https://github.com/NJ555/EnzyStab"><strong>Repository</strong></a></p>
    </td>
  </tr>
</table>

<!-- START_OSS -->
<!-- END_OSS -->

<br />

## Technical Ecosystem

| Domain | Technologies & Practices |
| :--- | :--- |
| **AI & Agents** | Python · LangGraph · FastMCP · PyTorch · Model Evaluation |
| **Backend & Cloud** | FastAPI · Node.js · Docker · Modal · Convex |
| **Frontend & Visualization** | TypeScript · Next.js · React · Tailwind CSS · Three.js |
| **Systems & Foundations** | C++ · SQL · Git · Linux · Automated Testing |

<br />

---

<p align="center">
  <sub>Neeraj Jayaswal &nbsp;·&nbsp; B.Tech Biotechnology, NIT Jalandhar &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/neeraj-jayaswal-62640a290">LinkedIn</a> &nbsp;·&nbsp; <a href="https://leetcode.com/u/55NJ555/">LeetCode</a> &nbsp;·&nbsp; <a href="mailto:njayaswal46@gmail.com">njayaswal46@gmail.com</a></sub>
</p>
