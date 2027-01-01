# Awesome construction MCP servers

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

MCP servers that connect an AI assistant to **construction software and data**: Revit, Archicad, Tekla, AutoCAD
and Civil 3D, IFC models, Navisworks, Procore, Bluebeam, Microsoft Project and Primavera, takeoff calculators,
building codes and OSHA. Each one has an honest caveat, because this space is young, most of it is under a year
old, and "works in the demo video" is not the same as "safe on your live project."

Every server is checked against the GitHub API for its licence, language, last commit and archived status.
That matters more than usual here: a lot of these projects are a few months old, several are forks of each
other, and some have no licence at all.

## How to read this list

- **Licence and activity are read from the API, not typed by hand.** "None declared" means all rights are
  reserved by default: you may read the code, but you may not assume you can reuse it. GPL and AGPL reach
  anyone who distributes the software or offers it as a service.
- **The caveat column is the point.** It says what catches people out, from a project's age to what it needs
  installed to what it can change.
- **We have not run these servers.** Descriptions come from each project's own README and repository
  description. Tool counts, supported versions and capability claims are the authors' own.
- **Stars measure attention, not safety.** A popular server can still run arbitrary code in your CAD session.
- **Projects we maintain are labelled** "Maintained by us" in the caveat column. They are listed because they
  fit, and held to the same format.
- **Nothing here is an endorsement or a security review.** Read what a server can do before you connect it to a
  live model or account.

<!-- begin:index -->
*62 servers checked against the GitHub API on 2027-01-01. Licence, language, last commit and archived status are read from the API, not typed by hand.*

### Revit and BIM authoring

Servers that let an assistant read and change a Revit model. This is the busiest corner of the list, with several overlapping projects and a lot of forks, so check which one you are looking at.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [mcp-servers-for-revit](https://github.com/mcp-servers-for-revit/mcp-servers-for-revit) | Three-part bridge (TypeScript MCP server, Revit plugin and command set) that lets an AI client read, create, modify and delete elements in a Revit project | Edits a live model, so work on a copy; the repository's GitHub description still calls it a fork of the original revit-mcp, which this monorepo replaced | MIT | C# | 2026-04-05 |
| [revit-mcp](https://github.com/mcp-servers-for-revit/revit-mcp) *(archived)* | The original Revit MCP server, now archived in favour of the mcp-servers-for-revit monorepo | Read-only and unmaintained; listed because older tutorials and forks still point at it | MIT | TypeScript | 2026-02-25 |
| [Horizun Revit MCP](https://github.com/HorizunGroup/horizun-revit-mcp) | Free add-in and MCP server for Revit 2023 to 2027 with a Windows installer; its README counts 110 tools for architectural and structural modelling | Tool counts are the project's own claims; created August 2026, so young | Apache-2.0 | C# | 2026-12-30 |
| [REVIT_MCP_study](https://github.com/shuotao/REVIT_MCP_study) | Tutorial repository on building a Revit MCP: a server forwards tool calls to a local Revit add-in that runs the Revit API workflow, with a demo video and a Traditional Chinese README | No licence declared, so you may read it but should not assume you can reuse it | none declared | C# | 2026-12-22 |
| [revit-mcp-server (LuDattilo)](https://github.com/LuDattilo/revit-mcp-server) | Revit 2023 to 2026 MCP server; its README lists 138 tools for project info, model authoring and more (its GitHub description says 80+) | The README wording matches mcp-servers-for-revit, so compare the two before choosing one | MIT | C# | 2026-07-03 |
| [RevitMCP](https://github.com/oakplank/RevitMCP) | pyRevit extension plus a Python server: a local web UI, or MCP over stdio for Claude Desktop, Claude Code and Codex | Needs pyRevit; one of the older projects here (March 2025) and still updated | MIT | C# | 2026-12-25 |
| [revit-mcp-server (Demolinator)](https://github.com/Demolinator/revit-mcp-server) | MCP server for Revit 2024 to 2027 through pyRevit, with 48 tools covering design, editing, analysis, clash detection, MEP, interop and documentation | Needs pyRevit; tool count is the project's own; created February 2026 | MIT | Python | 2026-12-20 |
| [Model MCP](https://github.com/sharafutdinovdi/revit-model-mcp) | Open source MCP server and add-in for Revit 2022 to 2027 that reads, checks and edits the open model, with one Undo entry per transactional edit and a workstation read-only lock | Needs Windows, a running Revit and an add-in whose release files are not code-signed; edits are on by default, so work on a copy or turn on the lock first; created September 2026, single maintainer; submitted by its author | MIT | C# | 2027-01-01 |
| [RevitMCPSDK](https://github.com/DTDucas/RevitMCPSDK) | Software development kit for writing your own Revit plugins that talk MCP over JSON-RPC 2.0 | A developer kit, not a ready-made assistant connector | MIT | C# | 2026-08-25 |
| [Revit MCP (Delures)](https://github.com/Delures/revit-mcp) | C# MCP server with 22 tools and an embedded C# engine for Revit 2019 to 2027: reads the model, creates elements, checks clashes and runs arbitrary C# in a live Revit session | Running arbitrary code inside Revit is powerful and risky; created November 2026 | AGPL-3.0 | C# | 2027-01-01 |
| [APS Revit MCP tools bundle](https://github.com/autodesk-platform-services/aps-sample-revit-mcp-tools-bundle) | Official Autodesk sample AppBundle for the Automation API for Revit 2027 that runs custom tools on Revit cloud models | A sample for developers, not a supported product; the tools half of a pair with the APS Revit Automation MCP server | MIT | C# | 2026-06-17 |
| [APS Revit Automation MCP server](https://github.com/autodesk-platform-services/aps-sample-mcp-server-revit-automation) | Official Autodesk sample remote (HTTP) MCP server that lets assistants such as Claude automate Revit through the APS Automation API | A sample to learn from; it runs against Autodesk's cloud Automation API rather than a Revit on your desktop | MIT | C# | 2026-03-09 |
| [AutoConst Revit MCP](https://github.com/hamzaabduljabbar/autoconst-revit-mcp) | Plain-English questions and actions on a Revit model (read, build, colour, audit, export), aimed at BIM, quantity surveying and estimating | A single-maintainer project; any quantities it reports need an estimator's check | MIT | Python | 2026-12-25 |

### Archicad, Tekla and structural

Archicad servers mostly sit on the Tapir add-on; Tekla and ETABS entries are fewer and earlier.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Tapir Archicad MCP](https://github.com/SzamosiMate/tapir-archicad-MCP) | Exposes every command of the Tapir add-on as an automatically generated MCP tool, so an assistant can explore and drive Archicad projects | Needs the Tapir add-on installed in Archicad | MIT | Python | 2027-01-01 |
| [Tekla MCP Server](https://github.com/teknovizier/tekla_mcp_server) | Tekla Structures MCP server for tool-based modelling automation through natural language, with an automated test suite | GPL-3.0, so software you distribute that builds on it must stay open; needs Tekla Structures | GPL-3.0 | Python | 2026-12-31 |
| [archicad-mcp (lgradisar)](https://github.com/lgradisar/archicad-mcp) | MCP server for Archicad that turns each Tapir command into one tool, built automatically from the command definitions | Needs the Tapir add-on and overlaps with Tapir Archicad MCP | MIT | JavaScript | 2026-09-30 |
| [Archicad-MCP (alesdev88)](https://github.com/alesdev88/Archicad-MCP) | Connects an MCP client to a running Archicad 29 (30 also works) on macOS and Windows, with delivery-readiness checks from YAML rules plus the JSON API | Created July 2026; check the rule format fits your office standards | MIT | JavaScript | 2026-12-29 |
| [ETABS docs search](https://github.com/PriyankGodhat/etabs-mcp-server-local-embeddings) *(no commits in 12+ months)* | MCP server that searches your own ETABS documentation with local embeddings, so nothing is sent to a hosted embedding service | Searches documents you supply; it does not drive ETABS or run analysis, and its commits stop in May 2025 | MIT | TypeScript | 2025-05-05 |
| [tekla-mcp-server (tempalg1n)](https://github.com/tempalg1n/tekla-mcp-server) | Tekla Structures MCP server that reads and analyses the open model and, after a preview, edits it and its drawings | Its README marks v0.9.0 as early development | MIT | C# | 2026-12-30 |
| [archicad-mcp-connector](https://github.com/davidharutyunyan/archicad-mcp-connector) | C++ add-on based server for Archicad 26 to 29; its README counts about 260 tools in 21 families, plus captured views of the result | Tool counts are the project's own; created October 2026 | MIT | C++ | 2026-10-24 |

### AutoCAD and Civil 3D

Drawing automation for DWG and DXF, live through COM or headless. Most can edit drawings, so run them on a copy.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [autocad-mcp (puran-water)](https://github.com/puran-water/autocad-mcp) | MCP server for AutoCAD LT with freehand AutoLISP execution, file-IPC and headless ezdxf backends, undo and redo | Its README describes it as part of the owner's own engineering workflow; AutoLISP execution runs code in your drawing session | MIT | Python | 2026-12-19 |
| [Autocad-MCP (U-C4N)](https://github.com/U-C4N/Autocad-MCP) | AutoCAD server for DWG and DXF: live AutoCAD through COM on Windows, or headless through ezdxf anywhere; its README counts 257 registered tools | Tool counts are the project's own; created April 2026 and moving fast | MIT | Python | 2026-12-22 |
| [best-cad-mcp](https://github.com/LokmenoWer/best-cad-mcp) | Local, handle-based AutoCAD server for Windows: inspect a DWG, plan guarded edits, validate and export visual evidence | Needs AutoCAD on Windows; created June 2026 | MIT | Python | 2026-12-31 |
| [autocad-mcp (ed-fos)](https://github.com/ed-fos/autocad-mcp) | In-process add-in server for AutoCAD 2027 and AutoCAD Architecture with 159 tools, including walls, doors, windows, spaces and slabs | Needs AutoCAD 2027; created September 2026 | Apache-2.0 | C# | 2026-12-16 |
| [autocad-mcp (2ez4gcx)](https://github.com/2ez4gcx/autocad-mcp) | AI drafting of construction drawing sets in AutoCAD (architecture, structure, interior, electrical, plumbing) with quantities checked by AutoCAD and live Excel workbooks | Built around Vietnamese standards (TCVN) with English and Vietnamese docs; its structural calculation is preliminary by its own description | MIT | JavaScript | 2026-12-28 |
| [autocad-mcp (thewisekape)](https://github.com/thewisekape/autocad-mcp) | Unified AutoCAD server combining file IPC, COM and headless DXF backends, with 22 tools and about 130 operations | All activity falls in a two-day window in April 2026, so treat as early | Apache-2.0 | Python | 2026-04-05 |
| [Horizun Civil 3D MCP](https://github.com/HorizunGroup/horizun-civil3d-mcp) | Civil 3D bridge with typed, dry-run, confirmed and re-verified writes, including surface comparisons and corridor targets | Needs Civil 3D; version 0.9.x per its README | Apache-2.0 | C# | 2026-12-30 |

### SketchUp, Rhino and Grasshopper

Design-side modelling tools. Useful for massing and quantities from a model, less so for documentation.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [SketchupMCP](https://github.com/mhyrr/sketchup-mcp) | Connects SketchUp to Claude for prompt-driven 3D modelling, scene creation and manipulation | No licence declared, although it is the most-starred SketchUp server and several forks exist; last commit April 2026 | none declared | Ruby | 2026-04-25 |
| [sketchup-mcp2](https://github.com/zinin/sketchup-mcp2) | SketchUp MCP server for prompt-driven 3D modelling from Claude or any MCP client | An MIT-licensed alternative to the unlicensed mhyrr/sketchup-mcp; created May 2026 | MIT | Ruby | 2026-11-26 |
| [Cordyceps](https://github.com/brookstalley/cordyceps) | Grasshopper MCP bridge: add components, wire connections, set values and manage groups, with Rhino baking, layers and materials | Needs Rhino and Grasshopper; created January 2026 | MIT | C# | 2026-12-24 |
| [SketchUp MCP (2ez4gcx)](https://github.com/2ez4gcx/sketchup-mcp) | Reads the open SketchUp model, runs quantity takeoffs by tag or material, models geometry, assigns materials, takes screenshots and runs Ruby | Takeoff is one feature among many; English and Vietnamese docs; created October 2026 | MIT | JavaScript | 2026-12-28 |
| [rhino-mcp (tanishqbhattad)](https://github.com/tanishqbhattad/rhino-mcp) | Rhino 8 MCP server; its README counts 128 tools for architectural modelling such as massing, floor plates, cores, facades, plans, sections and area schedules | Tool counts are the project's own; created May 2026 | MIT | Python | 2026-12-22 |
| [rhino-grasshopper-mcp](https://github.com/dongwoosuk/rhino-grasshopper-mcp) | Rhino and Grasshopper MCP with machine-learning based automatic layout optimisation | The claim that no other public tool does this is the author's own | MIT | Python | 2026-11-03 |

### IFC and openBIM

Servers that read, check or author IFC files without needing the authoring application open.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [openbim-mcp](https://github.com/helenkwok/openbim-mcp) *(no commits in 12+ months)* | Converts IFC files to fragment format, loads fragments and queries BIM data by category | Commits stop in September 2025 | MIT | TypeScript | 2025-09-18 |
| [ifcMCP](https://github.com/smartaec/ifcMCP) *(no commits in 12+ months)* | Python MCP server built on IfcOpenShell and FastMCP with tools to list entities and read their properties | All commits fall on one day in June 2025; a reference rather than a maintained tool | Apache-2.0 | Python | 2025-06-08 |
| [ifcx-mcp](https://github.com/louistrue/ifcx-mcp) | Authors IFC5 / IFCX building models through an assistant: spatial structure, geometry, materials and classification | Targets the newer IFC5 / IFCX format rather than the IFC4 files most tools use; no licence declared | none declared | TypeScript | 2026-04-12 |
| [IFC MCP (flinker-app)](https://github.com/flinker-app/ifc-mcp) | Inspects IFC files, creates IFC files and reports, opens models in a viewer and applies BCF viewpoints | Created June 2026; recently updated | Apache-2.0 | JavaScript | 2026-12-09 |
| [bim-ifc-mcp](https://github.com/zeussilver/bim-ifc-mcp) | Runs deterministic checks on IFC models (room areas, door widths, fire doors) against a TOML rule set and exports CSV or BCF 2.1 | All commits fall on one day in October 2026; no licence declared | none declared | Python | 2026-10-11 |
| [bim2data](https://github.com/constructelligence-lab/bim2data) | Offline MCP server and command line over IFC, DXF and DWG files: inspect, query with SQL, take off quantities, price and diff models | Maintained by us; created December 2026, and the tool count is the project's own | MIT | Python | 2026-12-28 |
| [ifcopenshell-mcp](https://github.com/Daviidro/ifcopenshell-mcp) | IfcOpenShell MCP with 8 tools to query, validate, convert and compare IFC files | All commits fall on one day in August 2026 | MIT | Python | 2026-08-09 |

### Model coordination

Clash detection and model federation through Navisworks and Speckle.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Navisworks_MCP](https://github.com/Aitology/Navisworks_MCP) | Two-part bridge for Navisworks: clash detection and grouping, selection and search sets, viewpoints, properties, colour overrides and more | No licence declared; needs Navisworks | none declared | C# | 2026-05-13 |
| [navisworks-mcp (BhaveshY)](https://github.com/BhaveshY/navisworks-mcp) | Navisworks Manage 2024 and 2027 server covering model QA, clash detection, viewpoints, sectioning, TimeLiner 4D and Quantification | Created November 2026 | MIT | C# | 2026-11-10 |
| [speckle-mcp (zohartito)](https://github.com/zohartito/speckle-mcp) | Read-only MCP server that browses Speckle projects, models, versions and object data | Read-only, so it cannot change anything; created August 2026 | MIT | Python | 2026-12-26 |

### Project management and documents

Connectors to the systems where RFIs, submittals, daily logs and drawings live. They act on your live account, so scope the credentials you give them.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [procore-mcp-server (TylerIlunga)](https://github.com/TylerIlunga/procore-mcp-server) | Exposes the full Procore REST API to assistants as an MCP server, written in TypeScript | Not made by Procore; it acts on your live Procore account, so use a limited-scope credential | MIT | TypeScript | 2026-12-31 |
| [Bluebeam-MCP](https://github.com/walkerladams01-rgb/Bluebeam-MCP-) | Reads Bluebeam Revu PDFs (takeoff quantities, drawings, sheet search) and adds Bluebeam-style markups without a Bluebeam Max subscription | Third-party project working from the data stored in the PDF; created September 2026 | MIT | Python | 2026-10-19 |
| [procore-mcp (rogers-obrien-rad)](https://github.com/rogers-obrien-rad/procore-mcp) *(no commits in 12+ months)* | Python MCP server for the Procore API with OAuth2 and access to project data and RFIs | No licence declared; last commit June 2025 | none declared | Python | 2025-06-09 |
| [Autodesk Forma MCP](https://github.com/vidatayebati/Autodesk-MCP) | Read-only server that lets Claude Desktop query Autodesk Forma project data (RFIs, issues, submittals, cost and Docs) through Autodesk Platform Services | No README or licence and a single day of commits, so treat it as a pointer rather than a tool | none declared | unknown | 2026-09-24 |
| [buildertrend-mcp (Cotlet)](https://github.com/cotlet-connect/buildertrend-mcp) | Unofficial Buildertrend connector: jobs, schedules, daily logs, change orders, bids, budgets, bills and leads through your signed-in account, with no API key | Works through your logged-in account, so check Buildertrend's terms first | Custom ('Other') licence file; read it before reuse | Python | 2026-12-09 |
| [construction-mcp-server (ConSpen)](https://github.com/ConSpen/construction-mcp-server) | Read-only MCP server that combines live construction project data with the project document library | Created November 2026; check which project system it connects to before relying on it | MIT | Python | 2026-11-07 |
| [keystone-aec-mcp](https://github.com/constructelligence-lab/keystone-aec-mcp) | Offline MCP server that reads IFC, DXF, Excel and PDF files, with RFI, submittal, spec revision, pay application and takeoff checks that cite page or cell | Maintained by us; checks were tested on generated sample files, so verify results against the source | Apache-2.0 | Python | 2026-12-28 |
| [lwc-procore-mcp](https://github.com/tduquetteii/lwc-procore-mcp) | Remote MCP server for Procore with OAuth sign-in, so the assistant acts with your Procore permissions | The README says it holds no user data, which is the project's own claim; created October 2026 | MIT | Python | 2026-10-30 |

### Scheduling

Microsoft Project and Primavera P6. The least crowded category here.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Microsoft Project MCP by CData](https://github.com/CDataSoftware/microsoft-project-mcp-server-by-cdata) *(archived)* | CData's Microsoft Project MCP server, archived with a pointer to its managed Connect AI service | Archived, and the replacement is a commercial managed product | MIT | Java | 2026-11-30 |
| [custom-primavera-mcp-server](https://github.com/Murry01/custom-primavera-mcp-server) | Read-only server for a Primavera P6 Professional SQLite database, so assistants can analyse live schedule data without an XER export | No licence declared; all commits fall on one day in June 2026 | none declared | Python | 2026-06-02 |
| [project-mcp-for-codex](https://github.com/nsforyou/project-mcp-for-codex) | Reads and changes Microsoft Project plans on Windows with a live preview before you apply or undo, through 30 MCP tools and a CLI | Chinese-language README; needs Windows and Microsoft Project; the repository holds only synthetic test plans | Custom ('Other') licence file; read it before reuse | Python | 2026-10-21 |

### Estimating, takeoff and cost

Quantity calculators and takeoff connectors. Anything a server returns is a draft until an estimator has checked it.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [construction-mcp](https://github.com/constructelligence-lab/construction-mcp) | Offline MCP server with cost codes, critical path, pay applications, change orders, earned value and quantity calculators | Maintained by us; planning aids that give drafts, not signed-off numbers | MIT | Python | 2027-01-01 |
| [takeoffmetric-mcp](https://github.com/tresor4k/takeoffmetric-mcp) | stdio MCP server that runs TakeoffMetric's 15 construction calculators and searches a table of estimating constants that each name a published source | A connector for one commercial product's engine | Custom ('Other') licence file; read it before reuse | JavaScript | 2026-12-23 |
| [Land Takeoffs MCP](https://github.com/landtakeoffs/land-takeoffs-mcp) | Plugin that connects an assistant to the Land Takeoffs sitework product: send a civil plan set or DWG, DXF or LandXML file and get quantities with source sheet and confidence, plus an Excel bid sheet | A connector to a commercial hosted service, so your drawings leave your machine | MIT | unknown | 2026-11-21 |

### Codes and safety

Search over building codes and OSHA rules. These help you find the clause, not decide compliance.

| Server | What it does in a construction workflow | Caveat | Licence | Language | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Canada_building_code_mcp](https://github.com/DavidCho1999/Canada_building_code_mcp) | Semantic search over 24,000+ sections of Canadian building codes, including the NBC, OBC and BCBC and 13 other codes | Search results are not the official text; verify against the adopted code | MIT | Python | 2026-01-27 |
| [osha-mcp](https://github.com/dtjohnson83/osha-mcp) | Makes OSHA 29 CFR 1910 (general industry) and 1926 (construction) queryable by AI agents | No licence declared; you provide your own Supabase database to run it | none declared | TypeScript | 2026-04-03 |
| [building-code-mcp](https://github.com/SamuraiBuddha/building-code-mcp) | Access to ICC and NFPA codes and local amendments, aimed at construction litigation expert witnesses | Code text is usually licensed by its publishers, so check what the server actually ships | MIT | Python | 2026-03-16 |
| [mcp-osha](https://github.com/pipeworx-io/mcp-osha) | OSHA standards (29 CFR) plus enforcement records: inspections, violations and penalties by establishment | Part of a hosted gateway, so queries go to a third-party service; its README calls it independent and unofficial | MIT | JavaScript | 2026-11-09 |
| [uk-building-code-mcp](https://github.com/LeoRickayzen/uk-building-code-mcp) *(no commits in 12+ months)* | Semantic search and retrieval over UK Building Regulations documents | Its README says heavy development and that features may break; no licence declared | none declared | Python | 2025-11-09 |

### Specs, registries and vendor docs

Not open-source servers: the places these servers get their definitions, credentials and discovery from, and vendors' hosted servers that have no public repository.

| Resource | What it is | Caveat |
| --- | --- | --- |
| [Model Context Protocol](https://modelcontextprotocol.io) | The open protocol specification and SDKs that every server here implements | Defines how tools are called, not what any particular server does safely |
| [Official MCP Registry](https://registry.modelcontextprotocol.io) | The registry where MCP servers publish metadata so clients can discover them | A directory, not an audit of what a listed server does |
| [Procore developer portal](https://developers.procore.com) | API documentation for the platform the Procore servers wrap | You need credentials from your own Procore account, and the servers inherit its permissions |
| [Constructable MCP server](https://constructable.ai/api-docs/mcp) | Documentation for Constructable's hosted MCP server, which lets an assistant read and, with permission, change your Constructable projects (RFIs, submittals, drawings, daily logs, budgets) through GraphQL query and mutation tools | Closed source and hosted by the vendor, so it is a docs link rather than a repository; needs a Constructable account and OAuth sign-in, and write tools appear only when your role allows writes |
| [Autodesk Platform Services](https://aps.autodesk.com) | The APIs behind the Autodesk cloud servers, including the Automation API and Forma data | Needs an APS app and its terms; the site refuses some automated requests |
<!-- end:index -->

## Before you connect an MCP server to a project

A short checklist that works for any of the above:

1. **Work on a copy.** Many of these servers can create, edit and delete elements in a Revit, Archicad or
   AutoCAD model. Point them at a copy of the model, not the one the team is working in.
2. **Scope the credentials.** For Procore, Buildertrend and similar, use a token with the narrowest permissions
   that does the job, and prefer a read-only account for the first week.
3. **Know where the data goes.** A local stdio server keeps your model on your machine. A hosted or remote
   server, or a connector to a commercial service, sends data elsewhere. Check which you have before you open a
   client's project.
4. **Check what it can execute.** Some servers run arbitrary AutoLISP, C# or Ruby inside the host application.
   That is powerful, and it is also a way to damage a model or leak a file.
5. **Prefer preview and confirm.** A few servers advertise dry-run, preview or confirmation steps before a
   write. When two servers do the same job, that is a reason to pick one.
6. **Match versions.** Revit, Archicad, AutoCAD and Navisworks servers each support specific releases. A server
   for Revit 2027 does not help a team on 2024.
7. **Test the three tools you need.** Counts like "257 tools" say little. Try the handful of operations you
   would actually use, on a model you know the answers to.
8. **Read the licence.** "None declared", GPL-3.0 and custom licences each mean something different if you
   plan to ship a product or run it inside a company.

## What is not here, and why

- **Servers with no public source.** Vendor-hosted servers cannot be verified through the GitHub API, so they
  are not in the table. The vendor documentation links at the end of the index are the place to look.
- **Empty or stub repositories.** A name, a tagline and no README, or a single commit with nothing behind it,
  is not listed. Many servers in this niche were created in the last few months; we include the ones that
  explain what they do.
- **Generic servers.** A database, web search or file server that happens to be used on a construction project
  is not construction-specific.
- **Dozens of near-duplicate forks.** There are many Revit and AutoCAD servers with similar names. We list the
  ones that differ in scope, licence or maintenance, and say when one looks like a derivative of another.
- **Commercial products** whose servers are closed source.

## How this list is built

Candidates were found by searching GitHub for MCP servers across Revit, Archicad, Tekla, AutoCAD, Civil 3D,
SketchUp, Rhino, IFC, Navisworks, Speckle, Procore, Bluebeam, Microsoft Project, Primavera, takeoff, building
codes and OSHA. We read each README before listing it.

`sources/servers.csv` holds the editorial part: name, URL, category, a plain description and a caveat. The script
`scripts/refresh.py` reads each GitHub repository through the API, writes `index/servers.json` and regenerates
the table between the markers above. A weekly GitHub Action does this automatically and a validation workflow
fails if the README has been edited by hand. Hand-edited licences and dates would drift, so they are not
allowed.

## Related lists

- [Awesome construction takeoff and estimating AI](https://github.com/constructelligence-lab/awesome-construction-takeoff-and-estimating-ai):
  open source takeoff, estimating and bill of quantities projects, including some of the servers above.
- [Open source construction tools](https://github.com/constructelligence-lab/open-source-construction-tools):
  the broader list across BIM, scheduling, GIS, structural and more, with the same caveats.
- [construction-mcp](https://github.com/constructelligence-lab/construction-mcp) and
  [construction agent skills](https://github.com/constructelligence-lab/construction-agent-skills): the AI
  tools we maintain.

## Contributing

Suggest a server with the [new entry form](../../issues/new?template=suggest_server.md) or send a pull request
that adds one row to `sources/servers.csv`. Give a plain description and an honest caveat, and say if you work
on it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Cite

See [CITATION.cff](CITATION.cff). The list is by [Constructelligence](https://constructelligence.co), a
construction intelligence company.

## Licence

The list is [CC BY 4.0](LICENSE). Every listed project keeps its own licence and belongs to its authors; see
[NOTICE.md](NOTICE.md).
