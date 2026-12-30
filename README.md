<div align="center">

<img src="banner.jpg" alt="MrScripty Banner" width="100%" />

<div align="center">

# Agent-First Systems, Graphs & Creative Tools

**[View my portfolio →](https://mrscripty.github.io/MrScripty/)**

I develop independent, reusable projects that can support many applications. Some began as experiments, and many contain areas of active research. Practical applications give that research real problems to solve and ways to test the results. Ideas can move between projects without becoming runtime dependencies.

<table>
<tr>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Pentimento"><img src="docs/portfolio/assets/stamps/pentimento.webp" alt="An octopus on a reef being painted in Pentimento" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Pentimento">Pentimento</a></b><br />Sculpt, texture, light and render in one scene</td>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Pixapillars"><img src="docs/portfolio/assets/stamps/pixapillars.webp" alt="A group of generated images in Pixapillars: whales, fox astronauts, ceramic monsters and beetles" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Pixapillars">Pixapillars</a></b><br />Endless walls of locally generated images</td>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Crispen"><img src="docs/portfolio/assets/stamps/crispen.webp" alt="A desert sunset being graded in Crispen" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Crispen">Crispen</a></b><br />Color grading that other programs can embed</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Rheon"><img src="docs/portfolio/assets/stamps/rheon.webp" alt="Curves of flow around a four-blade paddle in a stirred tank, simulated in Rheon" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Rheon">Rheon</a></b><br />3D fluid simulation and AI training data</td>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Kenoma"><img src="docs/portfolio/assets/stamps/kenoma.webp" alt="Muscles, nerves and bones of a bent right arm in Kenoma" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Kenoma">Kenoma</a></b><br />An arm moved by nothing but its muscles</td>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Pumas-Library"><img src="docs/portfolio/assets/stamps/pumas.webp" alt="The Pumas Library desktop app in dark and light themes" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Pumas-Library">Pumas Library</a></b><br />One local model library for every app</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Eidetic"><img src="docs/portfolio/assets/stamps/eidetic.webp" alt="Eidetic's script editor: a scene list, a screenplay page with AI-drafted text in blue, an AI panel and a timeline of scenes" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Eidetic">Eidetic</a></b><br />A memory system for shaping context over time</td>
<td width="33%" valign="top"><a href="https://github.com/MrScripty/Fire-Moss"><img src="docs/portfolio/assets/stamps/fire-moss.webp" alt="A shared Fire Moss board with a picture and a 3D model of a small rover" width="100%" /></a><br /><b><a href="https://github.com/MrScripty/Fire-Moss">Fire Moss</a></b><br />One endless board, shared without a server</td>
<td width="33%" valign="top"><a href="https://bc-ai-ecosystem.github.io/training-your-own-models/"><img src="docs/portfolio/assets/stamps/training-your-own-models.webp" alt="Cover of the book Training Your Own Models" width="100%" /></a><br /><b><a href="https://bc-ai-ecosystem.github.io/training-your-own-models/">Training Your Own Models</a></b><br />A project-first handbook for one 24 GB GPU</td>
</tr>
</table>

## Models, workflows & agent-first development

| Project | Purpose & current direction |
| --- | --- |
| [Pumas Library](https://github.com/MrScripty/Pumas-Library) | One local model library shared by every app on the machine. A Rust backend finds, downloads and imports models, keeps their metadata and runtime requirements beside the files, and serves them locally. Version 0.9 adds speech, video and image-to-3D models, managed runtimes and a new desktop app. |
| [Pantograph](https://github.com/MrScripty/Pantograph) | Node-based AI workflows across inference backends, with retained data and execution history for later inspection. Resource-aware scheduling that looks ahead across the graph is in development. |
| [Chrema](https://github.com/MrScripty/Chrema) | Agent composition from reusable components, designed to make inputs, decisions and outputs observable so people and other agents can inspect and refine them. Pumas models → Pantograph execution → Chrema composition describes the wider design; integrations are developing separately. |
| [Passeur](https://github.com/MrScripty/Passeur) | Local coding-agent delegation across providers, with durable tasks and repository coordination. Research into overlapping edits and structural coordination aims to reduce intervention and integration conflicts. |
| [Coding Standards](https://github.com/MrScripty/Coding-Standards) | Domain-modeling and agent-interface research using a graph-memory engine. Current typed MCP tools expose navigation and retained workflow state; the broader aim is agent-transparent observability for studying and improving interactions. |
| [Whip Docs](https://github.com/MrScripty/whip-docs) | Draws a codebase as an architect's model you can walk into. Follow a value through the code, move along the Git history, and write what should change on any part for a coding agent to pick up. Reads a dozen languages, on your own computer. |
| [Eidetic](https://github.com/MrScripty/Eidetic) | A clip-based knowledge graph for shaping context over time. Its first application is screenwriting: write the scenes you know, let the AI draft the rest, and see which later scenes no longer fit after a change. |
| [Pumas Playground](https://github.com/MrScripty/Pumas-Playground) | A local developer workbench for inspecting a running Pumas gateway, trying individual model operations and reviewing responses and receipts. It uses an existing runtime rather than installing models or inference providers. |

## Creative tools & applications

| Project | Purpose & current direction |
| --- | --- |
| [Pentimento](https://github.com/MrScripty/Pentimento) | A desktop 3D art app where sculpting, texture painting, modeling and rendering share one scene, with nothing to export or bake between steps. Written in Rust on Bevy. In active development, Linux only for now. |
| [Pixapillars](https://github.com/MrScripty/Pixapillars) | One prompt fills an endless wall of images or 3D models, generated on your own computer through Pumas Library. Change part of an image by painting over it, then arrange the good ones in 3D scenes with materials, light, a shot board and a timeline. |
| [Crispen](https://github.com/MrScripty/Crispen) | A color grading library in the manner of DaVinci Resolve's color page: node graphs, wheels, curves, keys, tracking, scopes and HDR export. Other programs embed it, agents drive it over JSON-RPC or MCP, and the desktop app is optional. |
| [Korino-Reaves](https://github.com/MrScripty/Korino-Reaves) | A fork-based Unreal asset-inspection and modding workbench, combining Godot, Svelte and native tooling to inspect, compare and extract assets. |
| [Tuldok](https://github.com/MrScripty/Tuldok) | Create and curate model-training datasets, review the data, and follow workflows through to training results. Current work includes image data and small-model experiments. |
| [Fire Moss](https://github.com/MrScripty/Fire-Moss) | An endless board a group edits together live in the browser, with notes, spreadsheets, diagrams, media and 3D models. Browsers connect to each other, with no account and no application server. [Open the app](https://mrscripty.github.io/Fire-Moss/). |
| [Book-Be-Gone](https://github.com/MrScripty/Book-Be-Gone) | A personal book-digitization utility: capture pages with a webcam, run OCR, review the result and export editable Markdown. |
| [Commonlight](https://github.com/MrScripty/Commonlight) | A portrait-studio prototype for BC + AI members, with consent-based capture, restrained photo cleanup, consistent presentation and optional shareable galleries. |
| [Lanternwake](https://github.com/MrScripty/Lanternwake) | An in-development Godot/C# 3D visual novel exploring guided and adaptive storytelling with local AI. The authored island mystery is distinct from optional AI conversations; current model-deployment and real-microphone qualification remain pending. |

## Physics & simulation research

| Project | Purpose & current direction |
| --- | --- |
| [Rheon](https://github.com/MrScripty/Rheon) | A 3D fluid simulator in development. It simulates water and air around solid parts, including moving ones such as a pump wheel or a washing machine agitator, on the CPU or an NVIDIA GPU. Its runs become training data for faster AI solvers. Force and turbulence predictions still need validation. |
| [Rheon Surrogate Lab](https://github.com/MrScripty/rheon-surrogate-lab) | Controlled experiments replacing Rheon's iterative pressure solve with learned models, retaining numerical comparisons and timing evidence. Results belong to their documented fixed-box conditions, not a general speed or accuracy guarantee. |
| [Kenoma](https://github.com/MrScripty/Kenoma) | A simulation of the human arm in which nothing is posed by hand: muscles pull on tendons, tendons pull on bones, and the bones turn at joints. A free [online book](https://mrscripty.github.io/Kenoma/) builds it from first principles. Deformable muscles are in progress. |

## Books & research

I write about the methods behind this work, from training models and producing datasets to making engineering decisions from evidence.

| Book | Focus |
| --- | --- |
| [Training Your Own Models on One 24 GB GPU](https://bc-ai-ecosystem.github.io/training-your-own-models/) | A project-first handbook spanning language, vision, embeddings, and other model families, with interactive learning tools. Vibe Authored by Dr.Puma; I transferred the project to BC+AI. |
| [Practical Data Analysis for Engineering Decisions](https://mrscripty.github.io/practical-data-analysis/) | Measurement, fair comparisons, uncertainty, and turning analysis into engineering decisions, with nine interactive examples and a reproducible companion. [Source](https://github.com/MrScripty/practical-data-analysis). |
| [Dataset Production](https://mrscripty.github.io/dataset-production/) | A methods-first fieldbook on building, reviewing, and releasing datasets, with educational examples covering labels, splits, synthetic data, and provenance. [Source](https://github.com/MrScripty/dataset-production). |

My other books include *Cooking the Cat*, *Contribution Belonging and Shared Power*, and *Knowledge Graphs and Agentic Memory*. *Cooking the Cat* is a personal account of my development approach, assembled by an agent analyzing engineering conversations.

The [Pantograph research collection](https://github.com/MrScripty/Pantograph/blob/b09380618224277e21fc5be2a2fe7ccc21e9d7dd/docs/research/README.md) brings together a book and papers on compatible inference backends, node execution, provenance, and resource-safe scheduling, plus a scheduler simulation report. These research editions document evidence and proposals that inform development.

## Longer-term direction

[Studio Whip](https://github.com/MrScripty/Studio-Whip) was the original starting point: a collaborative creative-production application for film and other visual storytelling. It remains a longer-term goal, with substantial foundational work and integration still ahead. The same foundations are intended for additional applications beyond the projects outlined here.

These projects are at different stages. Their repositories document current capabilities and work in progress; the connections here explain how practical tools and research inform each other.

---

<div align="center">

<!-- GH_STATS_START -->
<img src="https://github-readme-streak-stats.herokuapp.com/?user=MrScripty&theme=tokyonight&hide_border=true&background=00000000&cache_bust=20261230" alt="GitHub Streak" />
<br />
<br />
<!-- GH_STATS_END -->

</div>
