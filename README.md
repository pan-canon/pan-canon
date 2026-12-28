<!-- BEGIN GENERATED: PUBLICATION HEADER -->
# Canon Beruf

[Sam Starling](https://github.com/pan-canon) — Professional History & Documentary Evidence

**Edition 0.2.3 · English edition** · **[Download PDF](https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/beruf.pdf)**
<!-- END GENERATED: PUBLICATION HEADER -->

<p>
My work concerns software engineering and systems design across software architecture,
game systems, AI and LLM integration, DevOps, and applied engineering research.
At Zhovten Games, which I co-founded, I develop gameplay and narrative systems,
reusable game components, and the architectural contracts connecting design intent
with implementation. IRONCREED, the studio's applied IT and engineering practice,
extends these methods to software systems, infrastructure, automation, and
engineering mentorship. Its formation in 2026 records the institutional development
of the preceding independent practice.
</p>

<p>
Architecture, documentation, implementation and verification constitute a connected
engineering process. My methodological work examines software governance,
AI-assisted engineering, reproducible workflows and formalized implementation
contracts. <a href="#artifact-code-constitution">Code Constitution</a>, the
<a href="https://github.com/FOP-Oksana-Dubinetska/repository-licensing-policy">Repository Licensing Policy</a>
and <a href="#project-hmap">Horizontal Manifestation Map</a> provide complementary
practical contexts for this work, including continuing study of C++20 and WebAssembly.
My research identity is recorded in <a href="https://orcid.org/0009-0009-2621-6372">ORCID</a>.
</p>

<p><strong>Work in Progress</strong></p>

<p>
<strong>Programming Languages as Dialects of Formal Grammar</strong> — ongoing research.
<a href="#artifact-code-constitution">Code Constitution</a> serves as its living core,
connecting the developing theoretical framework with practical software governance,
implementation and verification. See <a href="#publication-chronicle">research and publications</a>.
</p>

<h2 id="beruf-map">BERUF Map</h2>

<p align="center">
  <img src="./assets/beruf-map-v.0.1.8.svg" alt="BERUF map: chronological carrier, LEBENSBUND lineage, FOP → Zhovten Games institutional lineage, InterDead, IRONCREED, historical work contexts, and documentary Evidence." width="100%">
</p>

<details>
<summary><strong>Mermaid Map</strong> · text representation for compatibility</summary>

<br>

```mermaid
block-beta
    columns 11

    %% ─────────────────────────────────────
    %% DERIVED PROJECTS / LONG-HORIZON COMMITMENTS
    %% ─────────────────────────────────────

    space:2
    RL["C1.1<br/>Family Relocation<br/>to Spouse's Home Country"]
    PT["C1.2<br/>Parenthood<br/>Tykhon"]
    space:4
    ID["C2.1.1<br/>InterDead"]
    space:2

    %% ─────────────────────────────────────
    %% SHARED-LIFE / ACTIVE SYSTEM
    %% ─────────────────────────────────────

    space:2
    LB["C1<br/>LEBENSBUND"]
    space:4
    FOP["C2<br/>FOP Oksana<br/>Dubinetska"]
    ZGS["C2.1<br/>Zhovten Games"]
    ICS["C2.1.2<br/>IRONCREED"]
    space

    %% ─────────────────────────────────────
    %% BERUF — MAIN HORIZONTAL CARRIER
    %% ─────────────────────────────────────

    B["BERUF"]
    H["2011<br/>Technical Help Desk<br/>Specialist"]
    M["2015<br/>Marriage"]
    T["2015<br/>Software Test<br/>Engineer"]
    S["2017<br/>Project Manager<br/>Copywriting Team"]
    W["2019<br/>Software Developer<br/>WordPress &amp; WooCommerce"]
    F["2021–2026<br/>Software Engineer<br/>Web Systems &amp;<br/>Integrations"]
    FI["2022<br/>Institutional<br/>transition<br/>FOP"]
    ZG["2025<br/>Software Engineer<br/>Game Systems Designer<br/>/ Co-Founder"]
    IC["2026<br/>Software Engineer<br/>Systems Designer<br/>/ Engineering Mentor<br/>/ Co-Founder"]
    space

    %% ─────────────────────────────────────
    %% HISTORICAL / COMPLETED — DOWN
    %% ─────────────────────────────────────

    space
    UC["uCoz"]
    space
    UK["uKit"]
    SC["Scuba Space"]
    GB["Glenbotal"]
    FR["Freelance"]
    space:4

    space
    EU["uCoz / uLearn<br/>Evidence"]
    space:2
    ES["Scuba Space<br/>Evidence"]
    EG["Glenbotal<br/>Evidence"]
    space:5

    space:4
    ET["Scuba Space<br/>team feedback"]
    space:6

    %% ─────────────────────────────────────
    %% MAIN HORIZONTAL CARRIER
    %% ─────────────────────────────────────

    B --- H
    H --- M
    M --- T
    T --- S
    S --- W
    W --- F
    F --- FI
    FI --- ZG
    ZG --- IC

    %% ─────────────────────────────────────
    %% UPPER HORIZONTAL SYSTEM
    %% ─────────────────────────────────────

    LB -."shared-life intersection".- FOP
    FOP --- ZGS
    ZGS --- ICS

    %% ─────────────────────────────────────
    %% UPWARD BRANCHES
    %% ─────────────────────────────────────

    M --- LB
    FI --- FOP
    ZG --- ZGS
    IC --- ICS

    %% Derived commitments / projects
    LB --- RL
    LB --- PT

    %% InterDead is a Zhovten Games subproject
    ZGS --- ID

    %% ─────────────────────────────────────
    %% DOWNWARD / HISTORICAL BRANCHES
    %% ─────────────────────────────────────

    H --- UC
    UC --- UK
    T --- UK
    S --- SC
    W --- GB
    F --- FR
    SC -."editorial-team continuity".-> FR
    UC -."Evidence".-> EU
    SC -."Evidence".-> ES
    SC -."Evidence".-> ET
    GB -."Evidence".-> EG

    %% ─────────────────────────────────────
    %% VISUAL LANGUAGE
    %% ─────────────────────────────────────

    classDef neutral fill:#ffffff,stroke:#64748B,color:#18202A,stroke-width:1px;
    classDef c1root fill:#FFF1F2,stroke:#9F1239,color:#4C0519,stroke-width:1.75px;
    classDef c1child fill:#FFF7F8,stroke:#E11D48,color:#4C0519,stroke-width:1.5px;
    classDef c2root fill:#FFFBEB,stroke:#92400E,color:#451A03,stroke-width:1.75px;
    classDef c2child fill:#FFF7ED,stroke:#B45309,color:#451A03,stroke-width:1.5px;
    classDef c2grand fill:#FFF7ED,stroke:#D97706,color:#451A03,stroke-width:1.5px;
    classDef label fill:#0000,stroke:#0000,color:#18202A,font-weight:bold;

    classDef evidence fill:#EFF6FF,stroke:#2563EB,color:#1E3A8A,stroke-width:1px;
    class B label;
    class EU,ES,ET,EG evidence;
    class H,M,T,S,W,F,FI,ZG,IC,UC,UK,SC,GB,FR neutral;
    class LB c1root;
    class RL,PT c1child;
    class FOP c2root;
    class ZGS c2child;
    class ID,ICS c2grand;
```

</details>

<h3 id="how-to-read-the-map">Map Notes</h3>

`BERUF` denotes the chronological carrier through which this map relates
professional activity to enduring personal and institutional commitments.
The term retains the occupational and vocational senses examined in Max
Weber's *The Protestant Ethic and the Spirit of Capitalism*. Within the
present model, these senses inform an account of the allocation of **finite,
non-renewable time**: roles identify periods of activity, while projects,
organizations and continuing systems branch from the points at which that
activity establishes a durable relation.

The map uses a route-based topology. Position expresses structural relation;
hue identifies lineage; lightness indicates lineage depth; and shape denotes
entity type. The carrier and its role chronology remain neutral. Structural
identifiers preserve the distinction between the **C1 / LEBENSBUND** lineage
and the **C2 / FOP institutional** lineage, including the individual identity
of descendants situated at the same depth.

The carrier orders role starts and milestones. Its compact labels use entry
years or broad phases. The [professional chronology](#professional-chronology)
gives the recorded duration of each role and shows where roles overlap.

The carrier records a single independent engineering role from September
2021 to August 2026. The lower Freelance node identifies the private-business
context. The [institutional transition in 2022](#role-2022-middle-full-stack)
marks the point from which the FOP lineage branches and continues across
subsequent roles. Tax registration and individual contract dates remain subject
to separate evidence. The C1 and C2 identifiers express lineage. Technical
contexts use local `STACK` entries and versioned `STACKSET` definitions in the
[technical reference](#stack-model).

<details>
<summary><strong>Map Annotations: Relations and Entity Types</strong></summary>

<br>

| Element | Interpretation |
| --- | --- |
| BERUF carrier | Order of entry into professional roles and personal milestones. Role duration appears in the professional chronology. |
| Above the carrier | Continuing life structures, intentional undertakings, personal milestones and systems extending beyond a single role or period. |
| Below the carrier | Historical work contexts, attached to the roles in which the work was performed. |
| Vertical connections | Derivation, attachment, ownership or emergence, as specified by the connected entities. |
| Secondary horizontal connections | Continuity, lineage or institutional derivation between enduring systems. Chronological time is expressed by the BERUF carrier. |
| STACK | The effective technical and production context of an individual node: technologies, languages, runtimes, platforms, architectural approaches, production methods and tooling. |
| STACKSET | A reusable, versioned definition referenced by a local stack. |
| Project | An intentional undertaking within a larger personal, professional or institutional system, including commercial, technical, creative, familial and civic commitments. |
| Subproject | An independently identifiable project layer within a larger project or system. |
| Artifact | A bounded output capable of outliving its production period: repository, application, publication, build, pipeline, specification or release. |
| Evidence | A documentary relation to the professional context the material supports. It establishes the scope of that support. Institutional affiliation follows the C1/C2 model. |
| Editorial-team continuity | A historical relation between Scuba Space and later independent work through recurring collaborators and working practices. Each role retains its own period. |

<p>
The upper institutional line connects entities with distinct functions.
<strong>FOP Oksana Dubinetska</strong> provides the legal and contractual
frame; <strong>Zhovten Games</strong> constitutes the studio and production
system; and <strong>IRONCREED</strong> constitutes its applied IT and
engineering practice. Their connection records institutional continuity
and derivation while preserving these differences in entity type.
</p>

<p>
Within the family lineage, project-level descriptions concern commitments
and undertakings. <strong>Parenthood / Tykhon</strong> denotes the parental
commitment and responsibility established through his birth. Tykhon is an
autonomous person; the project and artifact categories apply exclusively
to the undertaking and its outputs.
</p>

</details>

<details>
<summary><strong>Lineage Colours and Structural Identifiers</strong></summary>

<br>

<pre>
LINEAGE COLOR SYSTEM

BERUF / historical neutral
  carrier         #475569
  role / context  #64748B
  historical      #94A3B8

C1 · LEBENSBUND
  C1 root         #9F1239
  depth +1        #E11D48
  depth +2        #FB7185

C2 · FOP / institutional lineage
  C2 root         #92400E
  depth +1        #B45309
  depth +2        #D97706
  depth +3        #F59E0B

STRUCTURAL IDS

C1       LEBENSBUND
├── C1.1 Family Relocation to Spouse's Home Country
└── C1.2 Parenthood / Tykhon

C2       FOP Oksana Dubinetska
└── C2.1 Zhovten Games
    ├── C2.1.1 InterDead
    └── C2.1.2 IRONCREED

RULES

hue       = lineage
lightness = lineage depth
position  = topology / relation to BERUF
shape     = entity type

Sibling IDs are distinct even when their depth shade is identical.
Marriage and professional roles remain neutral BERUF nodes and serve
as intersection or origin points. Lineage roots carry the branch hues.

LEBENSBUND ↔ FOP denotes an intersection of shared life and
professional activity. A dashed edge with a rose-to-amber transition
distinguishes this relation from institutional derivation.

OUTSIDE THE MAP

Markdown cannot reliably reproduce exact lineage colors in text.
Visible headings and important cross-indexes therefore carry structural
IDs such as [C2], [C2.1], [C2.1.1], and [C2.1.2].
Monospace trees keep the same IDs where doing so improves orientation.
</pre>

</details>

<details>
<summary><strong>Presentation and Heading Conventions</strong></summary>

<br>

<h3 id="presentation-rules">Document Conventions</h3>

<p>
The visible reading sequence comprises the authored SVG map, the collapsed
Mermaid representation, explanatory notes, contents and the detailed role and
context records. The contents lead from professional chronology through
enduring structures to the documentary and technical references.
</p>

<p>
Supporting annotations, compatible representations, role descriptions,
system records, project architecture and implementation evidence are
disclosed through self-contained sections. Each section retains stable
anchors and a summary that identifies its subject independently of its
expanded content. Principal professional and system headings remain
visible when the associated records are collapsed.
</p>

| Heading | Structural function |
| --- | --- |
| H2 | BERUF role, personal milestone, transition note, cross-period institutional frame or major document section. |
| H3 | Directly associated organization, practice or context; subdivision of a major document section. |
| H4 | Project or subsystem nested within an H3 context. |

<p>
Heading depth expresses documentary containment. Institutional lineage is
identified separately by the C1 and C2 structural identifiers; a system
may be documented under the chronological role through which it enters
the professional account.
</p>

</details>

<h2 id="contents">Contents</h2>

<h3 id="professional-chronology">Professional Chronology</h3>

| Period | Role | Context |
| --- | --- | --- |
| Aug 2026–present | [Software Engineer / Systems Designer / Engineering Mentor / Co-Founder](#role-2026-senior-full-stack) | [IRONCREED](#ironcreed) |
| Oct 2025–present | [Software Engineer / Game Systems Designer / Co-Founder](#role-2025-game-systems-designer) | [Zhovten Games](#zhovten-games) |
| Sep 2021–Aug 2026 | [Software Engineer — Web Systems & Integrations](#role-2021-middle-full-stack) | [Private practice](#freelance) · [FOP Oksana Dubinetska from 2022](#role-2022-middle-full-stack) |
| Nov 2019–Aug 2021 | [Software Developer — WordPress & WooCommerce](#role-2019-junior-full-stack) | [Glenbotal](#glenbotal) |
| Oct 2017–Sep 2018 | [Project Manager, Copywriting Team](#role-2017-project-manager) | [Scuba Space](#scuba-space) |
| Oct 2015–Sep 2017 | [Software Test Engineer](#role-2015-software-test) | [uKit](#ukit) |
| Dec 2011–Oct 2015 | [Technical Help Desk Specialist](#role-2011-help-desk) | [uCoz](#ucoz) |

[2018–2019 · Professional Development](#development-2018-2019) covers the
interval between Scuba Space and Glenbotal.

<h3 id="enduring-structures">Enduring Structures &amp; Institutional Lineages</h3>

| ID | Structure | Relation to BERUF |
| --- | --- | --- |
| C1 | [LEBENSBUND](#lebensbund) | Continuing shared-life structure since [marriage](#role-2015-marriage) in 2015 |
| C1.1 | Family Relocation to Spouse's Home Country | Shared-life undertaking within C1 |
| C1.2 | Parenthood · Tykhon | Parental commitment within C1 since 2017 |
| C2 | [FOP Oksana Dubinetska](#fop-oksana-dubinetska) | Enters the professional model through the [institutional transition](#role-2022-middle-full-stack) in 2022 |
| C2.1 | [Zhovten Games](#zhovten-games) | Studio and production system within the C2 lineage |
| C2.1.1 | [InterDead](#interdead-project-map) | Game project within Zhovten Games |
| C2.1.2 | [IRONCREED](#ironcreed) | Applied IT and engineering practice within Zhovten Games |

The <a href="#hel-symbol">Origin of the Hel symbol</a> describes the brand's
relation to the shared-life and institutional lineages.

<h3 id="documentary-technical-reference">Documentary &amp; Technical Reference</h3>

- [Education](#education)
- [Documentary Evidence](#documentary-archive) · [Evidence methodology](#evidence-methodology) · [Professional recommendations and references](#professional-recommendations)
- [Selected Projects & Artifacts](#selected-work) · [Projects](#selected-projects) · [Artifacts](#selected-artifacts) · [Public records](#public-records)
- [Competitions & Collaborative Events](#external-participation) · [uCoz uHackathon](#record-uhackathon)
- [Stack Model](#stack-model) · [STACKSET registry](#stackset-registry) · [C++ runtime formalization](#stackset-cpp-status)
- [Publication Chronicle](#publication-chronicle)

<details>
<summary><strong>Detailed Index: Stacks, Runtime Surfaces and Evidence</strong></summary>

<br>

<pre>
BERUF :: CONTENTS
│
├── <a href="#role-2026-senior-full-stack">Software Engineer / Systems Designer / Engineering Mentor / Co-Founder</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   │   ├── USE → <a href="#stackset-unix-ops-v1">UNIX-OPS@1</a>
│   │   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   │   ├── USE → <a href="#stackset-llm-engineering-v1">LLM-ENGINEERING@1</a>
│   │   └── <a href="#role-2026-senior-full-stack-stack">OVERRIDE</a>
│   │
│   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
│       │
│       └── STACK
│           ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│           ├── USE → <a href="#stackset-unix-ops-v1">UNIX-OPS@1</a>
│           ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│           ├── USE → <a href="#stackset-cloudflare-web-v1">CLOUDFLARE-WEB@1</a>
│           ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│           ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│           ├── USE → <a href="#stackset-llm-engineering-v1">LLM-ENGINEERING@1</a>
│           └── <a href="#ironcreed-stack">OVERRIDE</a>
│
├── <a href="#role-2025-game-systems-designer">Software Engineer / Game Systems Designer / Co-Founder</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-game-systems-v1">GAME-SYSTEMS@1</a>
│   │   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   │   └── <a href="#role-2025-game-systems-designer-stack">OVERRIDE</a>
│   │
│   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│       │
│       ├── STACK
│       │   ├── USE → <a href="#stackset-game-systems-v1">GAME-SYSTEMS@1</a>
│       │   ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│       │   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│       │   └── <a href="#zhovten-games-stack">OVERRIDE</a>
│       │
│       └── [C2.1.1] <a href="#interdead-project-map">InterDead</a>
│           │
│           ├── <a href="#interdead-canon">Canon / System Definition</a>
│           ├── <a href="#interdead-runtime">Source Code / Runtime Surfaces</a>
│           │   ├── <a href="#interdead-it">InterDeadIT</a>
│           │   ├── <a href="#interdead-proto">InterDeadProto / NOIR</a>
│           │   ├── <a href="#interdead-core">InterDeadCore</a>
│           │   └── <a href="#interdead-cpp-core">C++20 Game Core — active development</a>
│           │
│           └── <a href="#interdead-research">Research / Engineering Support</a>
│
├── <a href="#role-2021-middle-full-stack">Software Engineer — Web Systems &amp; Integrations</a>
│   ├── <a href="#role-2022-middle-full-stack">2022 · Institutional transition</a>
│   │   └── [C2] <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   │   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   │   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │   └── <a href="#role-2021-middle-full-stack-stack">OVERRIDE</a>
│   │
│   └── <a href="#freelance">Freelance</a>
│       ├── <a href="#freelance-stack">STACK / OVERRIDE</a>
│       ├── client / project work
│       └── <a href="#russia-independent-work">Independent activity</a>
│
├── <a href="#role-2019-junior-full-stack">Software Developer — WordPress &amp; WooCommerce</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   │   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   │   └── <a href="#role-2019-junior-full-stack-stack">OVERRIDE</a>
│   │
│   └── <a href="#glenbotal">Glenbotal</a>
│       ├── <a href="#glenbotal-stack">STACK / OVERRIDE</a>
│       ├── premium-spirits subscription-commerce platform
│       └── <a href="#evidence-glenbotal">Glenbotal documentary record</a>
│
├── <a href="#role-2017-project-manager">Project Manager, Copywriting Team</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-editorial-pm-v1">EDITORIAL-PM@1</a>
│   │   └── <a href="#role-2017-project-manager-stack">OVERRIDE</a>
│   │
│   └── <a href="#scuba-space">Scuba Space</a>
│       ├── <a href="#scuba-space-stack">STACK / OVERRIDE</a>
│       └── <a href="#evidence-scuba-space">Scuba Space records</a>
│
├── <a href="#role-2015-software-test">Software Test Engineer</a>
│   │
│   ├── STACK
│   │   ├── USE → <a href="#stackset-qa-web-v1">QA-WEB@1</a>
│   │   └── <a href="#role-2015-software-test-stack">OVERRIDE</a>
│   │
│   └── <a href="#ukit">uKit</a>
│       └── <a href="#ukit-stack">STACK / OVERRIDE</a>
│
└── <a href="#role-2011-help-desk">Technical Help Desk Specialist</a>
    │
    ├── STACK
    │   ├── USE → <a href="#stackset-support-web-v1">SUPPORT-WEB@1</a>
    │   └── <a href="#role-2011-help-desk-stack">OVERRIDE</a>
    │
    └── <a href="#ucoz">uCoz</a>
        ├── <a href="#ucoz-stack">STACK / OVERRIDE</a>
        └── <a href="#evidence-ucoz-ulearn">uCoz / uLearn documentary record</a>

────────────────────────────────────────────────────────────────────

<a href="#selected-work">SELECTED PROJECTS &amp; ARTIFACTS</a>
│
├── <a href="#selected-projects">Projects</a>
│   ├── <a href="#project-interdead">InterDead</a>
│   ├── <a href="#project-elaris-process-optimization">004 · Process Optimization — Elaris Studio Games</a>
│   ├── <a href="#project-unae">011 · UNAE — Universal Narrative &amp; Adventure Engine</a>
│   └── <a href="#project-hmap">Horizontal Manifestation Map (HMAP)</a>
│
├── <a href="#selected-artifacts">Artifacts</a>
│   ├── <a href="#artifact-ukit-kb">uKit Knowledge Base</a>
│   ├── <a href="#glenbotal">Glenbotal subscription platform</a>
│   ├── <a href="#artifact-psyframework">PsyFramework</a>
│   ├── <a href="#artifact-safe-blind-zones">Safe / Blind Zones — Live Tester</a>
│   ├── <a href="#artifact-request-log">IRONCREED Request Log</a>
│   ├── <a href="#artifact-code-constitution">Code Constitution</a>
│   ├── <a href="#artifact-literate-programming">Literate Programming</a>
│   ├── <a href="#artifact-prompt-literate">Prompt-Literate Workflow</a>
│   ├── <a href="#artifact-canon-horror">Canon Horror Series</a>
│   ├── <a href="#artifact-zg-journal-template">ZG Journal Template</a>
│   └── <a href="#interdead-proto">InterDeadProto / NOIR</a>
│
└── <a href="#public-records">Public records</a>
    ├── <a href="#record-uhackathon">2015 · Closed uHackathon / uTeam</a>
    └── <a href="#record-wordpress-profile">WordPress.org · IRONCREED profile</a>
</pre>

</details>

---

<h2 id="role-2026-senior-full-stack">2026 · Software Engineer / Systems Designer / Engineering Mentor / Co-Founder</h2>
<a id="role-2026-senior-full-stack-stack"></a>

<details>
<summary><strong>Role details · August 2026–present · IRONCREED</strong></summary>

<br>

<p>
Since August 2026, I have worked through IRONCREED in a role that combines
hands-on full-stack engineering with systems architecture, infrastructure,
automation, delivery, technical documentation, verification, code review,
and engineering mentorship.
</p>

<p>
The engineering scope encompasses implementation, technical direction,
working methods, architectural decisions, review standards and the
transfer of reusable practices between projects. These responsibilities
complement the systems-design and implementation remit of my parallel
studio role at Zhovten Games.
</p>

<pre>
ROLE :: SOFTWARE ENGINEER / SYSTEMS DESIGNER / ENGINEERING MENTOR / CO-FOUNDER
│
├── PERIOD
│   └── August 2026–present
│
├── CONTEXT
│   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
│
├── DESCRIPTION
│   ├── end-to-end web engineering
│   ├── systems architecture
│   ├── infrastructure and automation
│   ├── deployment and delivery
│   ├── security-oriented hardening
│   ├── technical documentation
│   ├── internal tooling
│   └── verification
│
├── RESPONSIBILITY
│   ├── hands-on engineering
│   ├── technical direction
│   ├── architectural decisions
│   ├── code review
│   ├── review / verification standards
│   ├── engineering mentorship
│   └── reusable-method transfer across projects
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-unix-ops-v1">UNIX-OPS@1</a>
│   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   ├── USE → <a href="#stackset-llm-engineering-v1">LLM-ENGINEERING@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → architecture, review, mentoring and verification
│       │          are role-level responsibilities
│       ├── NOTE → platform-, runtime- and client-specific technologies
│       │          resolve on the corresponding child system,
│       │          project or artifact
│       └── NOTE → this role stack does not absorb the independent
│                  InterDead C++ Game Core
│
└── SYSTEMS / PROJECTS
    └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
        applied IT and engineering practice
</pre>

</details>

<h3 id="ironcreed">[C2.1.2] IRONCREED</h3>
<a id="ironcreed-stack"></a>
<a id="ironcreed-governance"></a>
<a id="ironcreed-licensing"></a>
<a id="ironcreed-prompt-literate"></a>
<a id="ironcreed-warden"></a>
<a id="ironcreed-material-cycle"></a>

<details>
<summary><strong>Practice scope, stack, working model and references</strong></summary>

<br>

<p>
IRONCREED is the applied IT and engineering practice of Zhovten Games
and the personified engineering process behind its IT practice.
</p>

<p>
It integrates development, infrastructure, automation, security,
research, technical publishing and verification within systems whose
structure and changes can be examined. Implementation, documentation,
research and verification constitute interdependent parts of a single
engineering process.
</p>

<pre>
IRONCREED
│
├── LINEAGE
│   └── C2.1.2 · FOP Oksana Dubinetska → Zhovten Games → IRONCREED
│
├── TYPE
│   └── applied IT / engineering practice
│
├── PARENT
│   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│
├── LEGAL / CONTRACTUAL FRAME
│   └── <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
│
├── INSTITUTIONAL LINEAGE
│   └── [C2] FOP Oksana Dubinetska → [C2.1] Zhovten Games → [C2.1.2] IRONCREED
│
├── IDENTITY
│   ├── engineering practice
│   └── personified engineering process
│
├── SCOPE
│   ├── Systems Architecture
│   ├── Full-Stack Web Development
│   ├── DevOps / Infrastructure Engineering
│   ├── Cloudflare / Cloud Infrastructure
│   ├── Automation / CI/CD
│   ├── Security / Configuration Control
│   ├── Technical Documentation
│   ├── Technical Publishing
│   ├── Knowledge Engineering
│   ├── Corporate Knowledge for LLMs
│   ├── Machine-Readable Websites
│   └── Independent Verification
│
├── RESPONSIBILITY :: SAM
│   ├── Software Engineer
│   ├── Systems Designer
│   ├── Engineering Mentor
│   ├── Co-Founder
│   ├── full-stack engineering
│   ├── systems architecture
│   ├── infrastructure
│   ├── automation
│   └── project verification
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-unix-ops-v1">UNIX-OPS@1</a>
│   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   ├── USE → <a href="#stackset-cloudflare-web-v1">CLOUDFLARE-WEB@1</a>
│   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│   ├── USE → <a href="#stackset-llm-engineering-v1">LLM-ENGINEERING@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → security and independent verification are
│       │          practice-wide concerns; concrete controls
│       │          resolve at project level
│       ├── NOTE → CMS, application runtime, containerization,
│       │          Node.js, TypeScript and other implementation
│       │          stacks are attached only where actually used
│       └── NOTE → game-runtime C++ is intentionally excluded:
│                  it belongs to InterDead under Zhovten Games
│
├── WORKING MODEL
│   ├── Governance
│   │   └── <a href="https://github.com/FOP-Oksana-Dubinetska/code-constitution">Code Constitution</a>
│   │       project rules / architectural constraints /
│   │       authority / change / verification
│   │
│   ├── Licensing
│   │   └── <a href="https://github.com/FOP-Oksana-Dubinetska/repository-licensing-policy">Repository Licensing Policy</a>
│   │       ownership / authorship / reuse /
│   │       distribution / licensing boundaries
│   │
│   └── LLM-assisted engineering
│       └── <a href="https://github.com/IRONCREED/prompt-literate-workflow">Prompt-Literate Workflow</a>
│           bounded generation / review /
│           validation / traceable acceptance
│           published method; development on hold
│
├── SYSTEMS / METHODS
│   ├── <a href="https://wordpress.org/plugins/ironcreed-request-log/">IRONCREED Request Log</a>
│   │   WordPress request-observation plugin / public directory release
│   │
│   ├── WARDEN
│   │   independent verification boundary
│   │   ├── route availability
│   │   ├── configuration integrity
│   │   ├── data structure
│   │   ├── security rules
│   │   ├── build correctness
│   │   ├── regressions
│   │   └── project-specific invariants
│   │
│   └── <a href="https://web.zhovten.games/en/pages/material-cycle">Material Cycle</a>
│       └── Idea or IT case
│           → Research and record
│           → IRONCREED adaptation
│           → Verification and the next change
│
└── REFERENCES
    ├── <a href="https://github.com/IRONCREED">GitHub organization</a>
    ├── <a href="https://github.com/IRONCREED/.github/blob/main/profile/README.md">Canonical GitHub profile</a>
    ├── <a href="https://profiles.wordpress.org/ironcreed/">WordPress.org profile</a>
    ├── <a href="https://wordpress.org/plugins/ironcreed-request-log/">IRONCREED Request Log</a>
    ├── <a href="https://web.zhovten.games/en/pages/about">About / public entry point</a>
    ├── <a href="https://www.linkedin.com/company/IRONCREED">LinkedIn</a>
    └── <a href="https://github.com/pan-canon">Sam / GitHub</a>
</pre>

</details>

---

<h2 id="role-2025-game-systems-designer">2025 · Software Engineer / Game Systems Designer / Co-Founder</h2>
<a id="role-2025-game-systems-designer-stack"></a>

<details>
<summary><strong>Role details · October 2025–present · Zhovten Games</strong></summary>

<br>

<p>
Since October 2025, I have worked within Zhovten Games on gameplay systems,
technical design and the implementation layer that connects narrative
structure with executable game logic.
</p>

<p>
The role focuses on systems architecture and technical implementation:
quest and progression logic, state and dependency modelling, prototypes,
runtime integration, development constraints, and the translation of
design concepts into structures that can be implemented and maintained.
</p>

<pre>
ROLE :: SOFTWARE ENGINEER / GAME SYSTEMS DESIGNER / CO-FOUNDER
│
├── PERIOD
│   └── October 2025–present
│
├── CONTEXT
│   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│
├── DESCRIPTION
│   ├── gameplay systems
│   ├── technical design
│   ├── narrative-system integration
│   ├── quest / progression logic
│   ├── state / dependency modelling
│   ├── prototyping
│   └── technical implementation
│
├── RESPONSIBILITY
│   ├── gameplay systems architecture
│   ├── implementation-ready technical design
│   ├── system-level integration
│   ├── project architecture
│   ├── prototypes / tooling
│   └── engineering constraints for game systems
│
├── STACK
│   ├── USE → <a href="#stackset-game-systems-v1">GAME-SYSTEMS@1</a>
│   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → concrete languages and runtimes resolve
│       │          on individual projects and artifacts
│       ├── NOTE → web technologies used by InterDead are not
│       │          promoted to the role-level stack
│       └── NOTE → C++20 is an active project runtime
│                  until CXX-GAME-RUNTIME@1 can be defined
│
└── SYSTEMS / PROJECTS
    └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
        └── [C2.1.1] <a href="#interdead-project-map">InterDead</a>
</pre>

</details>

<h3 id="zhovten-games">[C2.1] Zhovten Games</h3>
<a id="zhovten-games-stack"></a>

<details>
<summary><strong>Studio scope, responsibility, stack and projects</strong></summary>

<br>

<p>
Zhovten Games is an independent game development studio combining
narrative design, production and systems engineering. The studio connects
game mechanics, narrative structure and monetisation into coherent,
implementable player experiences.
</p>

<p>
My technical responsibility inside the studio centres on gameplay systems
architecture, technical implementation and system-level integration.
Concrete runtimes and implementation technologies belong to individual
projects rather than being projected onto the studio as a whole.
</p>

<pre>
ZHOVTEN GAMES
│
├── LINEAGE
│   └── C2.1 · FOP Oksana Dubinetska → Zhovten Games
│
├── TYPE
│   └── studio / production system
│       independent game development studio
│
├── LEGAL / CONTRACTUAL FRAME
│   └── <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
│
├── INSTITUTIONAL CONTINUITY
│   └── [C2] FOP Oksana Dubinetska → [C2.1] Zhovten Games
│
├── SCOPE
│   ├── narrative design
│   ├── game systems design
│   ├── production
│   ├── technical implementation
│   ├── game economy / monetisation design
│   ├── prototyping
│   └── research / publication
│
├── RESPONSIBILITY :: SAM
│   ├── Co-Founder
│   ├── Software Engineer
│   ├── Game Systems Designer
│   ├── gameplay systems architecture
│   ├── technical implementation
│   └── system-level integration
│
├── STACK
│   ├── USE → <a href="#stackset-game-systems-v1">GAME-SYSTEMS@1</a>
│   ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → studio-level stack describes recurring methods
│       │          rather than every implementation technology
│       └── NOTE → engine, runtime, web and tooling stacks resolve
│                  inside individual studio projects
│
├── PROJECTS
│   └── [C2.1.1] <a href="#interdead-project-map">InterDead</a>
│       narrative horror system / game in development
│
└── REFERENCES
    ├── <a href="https://github.com/Zhovten-Games">GitHub organization</a>
    ├── <a href="https://zhovten.games/">Studio website</a>
    ├── <a href="https://zhovten.games/projects/interdead/">InterDead project record</a>
    ├── <a href="https://zhovten-games.itch.io/">itch.io</a>
    └── <a href="https://www.linkedin.com/company/zhovten-games/">LinkedIn</a>
</pre>

</details>

<h4 id="interdead-project-map">[C2.1.1] InterDead</h4>
<a id="interdead-stack"></a>
<a id="interdead-canon"></a>
<a id="interdead-canon-stack"></a>
<a id="interdead-runtime"></a>
<a id="interdead-it"></a>
<a id="interdead-proto"></a>
<a id="interdead-core"></a>
<a id="interdead-cpp-core"></a>
<a id="interdead-runtime-stack"></a>
<a id="interdead-research"></a>
<a id="interdead-research-stack"></a>

<details>
<summary><strong>Architecture, repositories, runtime contours and research</strong></summary>

<br>

<p>
InterDead is a co-authored Zhovten Games narrative horror system built across
game systems, public interfaces, reusable domain packages, prototypes,
canon infrastructure, and supporting research.
</p>

<p>
The public web and prototype contour and the independent game runtime
occupy distinct architectural positions. <strong>InterDeadCore</strong> is
the existing TypeScript monorepo for shared web-side domain packages.
The future game runtime is centred on an independent <strong>C++ Game
Core</strong>, with Unreal and Web / WASM defined as parallel projections
through adapters.
</p>

<pre>
INTERDEAD
│
├── LINEAGE
│   └── C2.1.1 · FOP Oksana Dubinetska → Zhovten Games → InterDead
│
├── STATUS
│   └── in development
│
├── ORIGIN
│   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│
├── OWNERSHIP
│   └── co-authored Zhovten Games studio project
│
├── RESPONSIBILITY :: SAM
│   ├── game systems
│   ├── technical architecture
│   ├── implementation
│   ├── web / prototype systems
│   └── system-level integration
│
├── STACK
│   ├── USE → <a href="#stackset-game-systems-v1">GAME-SYSTEMS@1</a>
│   ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│   ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → the project stack is intentionally broad
│       ├── NOTE → web, prototype and domain-package technologies
│       │          resolve on their respective repositories
│       └── NOTE → C++ runtime technologies remain outside USE
│                  until CXX-GAME-RUNTIME@1 is defined
│
├── 02. CANON / SYSTEM DEFINITION
│   │
│   ├── <a href="https://interdead.fandom.com/wiki/InterDead_Wiki">InterDead Wiki</a>
│   │   Public canon surface.
│   │   Defines entities, terminology, relationships,
│   │   protocols and world-facing canonical structure.
│   │
│   ├── <a href="https://github.com/Zhovten-Games/InterDeadReferenceLibrary">InterDead Reference Library</a>
│   │   Public development-facing reference layer.
│   │   Curated technical notes, standards, primers,
│   │   research materials and safe public references.
│   │
│   └── STACK
│       ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
│       ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
│       └── OVERRIDE
│           ├── ADD  → public wiki
│           ├── ADD  → reference-library structure
│           └── NOTE → public canon and development references
│                      serve different surfaces but remain aligned
│
├── 03. SOURCE CODE / RUNTIME SURFACES
│   │
│   ├── CURRENT WEB / PROTOTYPE CONTOUR
│   │   │
│   │   ├── <a href="https://github.com/Zhovten-Games/InterDeadIT">InterDeadIT</a>
│   │   │   Public website and entry point into the InterDead system.
│   │   │
│   │   │   Responsibilities
│   │   │   ├── landing / public-facing surface
│   │   │   ├── localized content
│   │   │   ├── JavaScript UI controllers / services
│   │   │   ├── mini-game shortcodes
│   │   │   └── host integration for shared domain packages
│   │   │
│   │   │   STACK
│   │   │   ├── USE → <a href="#stackset-cloudflare-web-v1">CLOUDFLARE-WEB@1</a>
│   │   │   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │   │   │
│   │   │   └── OVERRIDE
│   │   │       ├── REMOVE → KV
│   │   │       ├── ADD    → Hugo
│   │   │       ├── ADD    → JavaScript UI layer
│   │   │       ├── ADD    → Twemoji
│   │   │       ├── ADD    → Prettier
│   │   │       └── NOTE   → identity / EFBD domain logic is
│   │   │                    delegated to shared packages
│   │   │
│   │   ├── <a href="https://github.com/Zhovten-Games/InterDeadProto">InterDeadProto / NOIR</a>
│   │   │   Prototype-first foundation and narrative-driven
│   │   │   interface prototype.
│   │   │
│   │   │   Runtime
│   │   │   ├── ES6 modules
│   │   │   ├── deterministic narrative / UI flows
│   │   │   ├── host integration hooks
│   │   │   └── iframe / standalone launch modes
│   │   │
│   │   │   Repository topology
│   │   │   ├── proto-dev  → canonical source implementation
│   │   │   └── proto      → production build / deployment branch
│   │   │
│   │   │   STACK
│   │   │   ├── USE → <a href="#stackset-node-tooling-v1">NODE-TOOLING@1</a>
│   │   │   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │   │   │
│   │   │   └── OVERRIDE
│   │   │       ├── ADD  → browser-native ES6 modules
│   │   │       ├── ADD  → Local Build Lab
│   │   │       ├── ADD  → Cloudflare deployment target
│   │   │       ├── ADD  → itch.io deployment target
│   │   │       └── NOTE → deployment compatibility rewrites
│   │   │                  are pipeline-driven and must not
│   │   │                  mutate canonical source semantics
│   │   │
│   │   └── <a href="https://github.com/Zhovten-Games/InterDeadCore">InterDeadCore</a>
│   │       Shared TypeScript domain-package monorepo.
│   │       Presentation-independent identity, EFBD and
│   │       framework logic consumed by downstream hosts.
│   │
│   │       Packages
│   │       ├── @interdead/identity-core
│   │       │   identity / authentication kernel
│   │       │   with pluggable storage
│   │       │
│   │       ├── @interdead/efbd-scale
│   │       │   EFBD scoring domain for adaptive horror design
│   │       │
│   │       └── @interdead/framework
│   │           modular UI framework runtime for host integrations
│   │
│   │       STACK
│   │       ├── USE → <a href="#stackset-typescript-application-v1">TYPESCRIPT-APPLICATION@1</a>
│   │       ├── USE → <a href="#stackset-node-tooling-v1">NODE-TOOLING@1</a>
│   │       ├── USE → <a href="#stackset-hexagonal-systems-v1">HEXAGONAL-SYSTEMS@1</a>
│   │       ├── USE → <a href="#stackset-cloudflare-web-v1">CLOUDFLARE-WEB@1</a>
│   │       │
│   │       └── OVERRIDE
│   │           ├── REMOVE → Cloudflare Pages
│   │           ├── ADD    → independently versioned packages
│   │           ├── ADD    → object-oriented domain aggregates
│   │           ├── ADD    → shared data contracts
│   │           └── NOTE   → Workers / D1 / KV are
│   │                        host-provided bindings
│   │
│   ├── GAME RUNTIME CONTOUR
│   │   │
│   │   ├── Scenario
│   │   │   separate linguistic / narrative source
│   │   │
│   │   └── C++ Game Core
│   │       headless game-system runtime
│   │
│   │       Architecture
│   │       ├── scenario / game data enters the core
│   │       ├── core owns executable game logic
│   │       ├── adapters remain thin
│   │       │
│   │       ├── Unreal
│   │       │   └── native game projection / adapter
│   │       │
│   │       └── Web / WASM
│   │           └── browser projection / adapter
│   │
│   │       STACK
│   │       └── NOT YET NORMALIZED
│   │           ├── C++ is established as the core language
│   │           ├── CXX-GAME-RUNTIME@1 does not yet exist
│   │           ├── build / test stack awaits implementation evidence
│   │           └── Unreal / WASM details remain project-local
│   │
│   └── RUNTIME STACK SUMMARY
│       ├── Web / public surface
│       │   └── InterDeadIT
│       ├── Prototype
│       │   └── InterDeadProto / NOIR
│       ├── Shared web-side domain packages
│       │   └── InterDeadCore
│       └── Game runtime
│           └── independent C++20 Game Core
│
└── 04. RESEARCH / ENGINEERING SUPPORT
    │
    ├── <a href="https://github.com/Zhovten-Games/InterDeadReferenceLibrary/tree/main/research">Reference Library / research</a>
    │   Research informing game systems, canon design,
    │   communication models and implementation decisions.
    │
    ├── <a href="https://github.com/Zhovten-Games/PsyFramework">PsyFramework</a>
    │   Research / tooling environment for experimental
    │   psyche mechanics and fear-model prototypes.
    │
    ├── <a href="https://github.com/Zhovten-Games/literate-programming">Literate / Prompt-Literate methodology</a>
    │   Engineering-methodology track for reproducible,
    │   reviewable development workflows.
    │
    └── STACK
        ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
        ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
        └── OVERRIDE
            └── NOTE → concrete research tools and experimental
                       implementations remain attached to the
                       corresponding artifact or repository
</pre>

</details>

---

<h2 id="role-2022-middle-full-stack">2022 · Institutional transition</h2>

<p>
From 2022, my independent client work developed within the institutional and
contractual framework of <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>.
The year marks an intersection of the enduring C2 lineage with the professional
carrier. The legal registration date and individual contract dates remain subject
to separate evidence. The <a href="#role-2021-middle-full-stack">Software Engineer
— Web Systems &amp; Integrations</a> record documents the full role period.
</p>

---

<h2 id="role-2021-middle-full-stack">2021–2026 · Software Engineer — Web Systems &amp; Integrations</h2>
<a id="role-2021-middle-full-stack-stack"></a>

<details>
<summary><strong>Role details · September 2021–August 2026 · Private practice</strong></summary>

<br>

<p>
From September 2021 to August 2026, I worked in independent private practice
across client-side and server-side web development, integrations, automation,
deployment, infrastructure maintenance and production support.
</p>

<p>
This period connected my earlier WordPress contract work with the later
IRONCREED practice. The work remained client- and project-oriented,
but expanded from implementation into consulting, code review, onboarding,
technical decisions, delivery, and practical knowledge transfer.
</p>

<pre>
ROLE :: SOFTWARE ENGINEER — WEB SYSTEMS &amp; INTEGRATIONS
│
├── PERIOD
│   └── September 2021–August 2026
│       <a href="#role-2022-middle-full-stack">2022 · institutional transition</a>
│
├── CONTEXT
│   └── <a href="#freelance">Private practice / Freelance</a>
│
├── DESCRIPTION
│   ├── client-side development
│   ├── server-side development
│   ├── web application maintenance
│   ├── third-party integrations
│   ├── API / webhook integration
│   ├── existing-infrastructure support
│   ├── build / deployment work
│   └── production troubleshooting
│
├── RESPONSIBILITY
│   ├── end-to-end implementation
│   ├── technical consulting
│   ├── code review
│   ├── onboarding
│   ├── practical knowledge sharing
│   └── project-specific technical decisions
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │
│   └── OVERRIDE
│       ├── ADD  → Laravel
│       ├── NOTE → exact framework and infrastructure mix
│       │          varied by client and project
│       ├── NOTE → APIs and webhooks are recurring integration
│       │          mechanisms rather than a single project stack
│       └── NOTE → later IRONCREED practices should not be
│                  projected backward onto this period
│
└── CONTEXT / INTERSECTIONS
    ├── <a href="#freelance">Freelance</a>
    ├── <a href="#lebensbund">LEBENSBUND</a>
    └── <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
        legal / contractual frame from 2022 and for later systems
</pre>

</details>

<h3 id="freelance">Freelance</h3>
<a id="freelance-stack"></a>

<details>
<summary><strong>Work context, stack and transition to IRONCREED</strong></summary>

<br>

<p>
Freelance denotes the independent client-work context of the 2021–2026
period. Its documentary function is to identify the mode of professional
activity and the projects undertaken within that context. The lower map
node records the independent private-business practice throughout this period.
</p>

<p>
Projects differed in platform and scope, but the recurring pattern was
end-to-end web engineering: understanding an existing system, implementing
or repairing the required layer, integrating external services, and
bringing the result through deployment or production support.
</p>

<pre>
FREELANCE
│
├── TYPE
│   └── independent client work / professional context
│
├── PERIOD
│   └── September 2021–August 2026
│
├── STATUS
│   └── historical / superseded by IRONCREED as the
│       primary branded engineering practice
│
├── SCOPE
│   ├── web applications
│   ├── websites / CMS systems
│   ├── backend implementation
│   ├── frontend implementation
│   ├── third-party integrations
│   ├── API / webhook work
│   ├── deployment
│   ├── production support
│   └── technical consulting
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
│   │
│   └── OVERRIDE
│       ├── ADD  → Laravel
│       ├── NOTE → WordPress and Laravel represent recurring
│       │          environments, not mandatory components
│       │          of every engagement
│       ├── NOTE → operating-system and cloud technologies
│       │          remain project-local unless independently
│       │          evidenced for a specific engagement
│       └── NOTE → client-specific technologies belong to
│                  their project or artifact nodes
│
└── TRANSITION
    └── independent freelance practice
        → shared methods / standards / public identity
        → <a href="#ironcreed">IRONCREED</a>
</pre>

</details>

---

<h3 id="russia-independent-work">Independent activity — historical context</h3>

<details>
<summary><strong>Collaborator continuity and institutional transition</strong></summary>

<br>

At Scuba Space I led the team of writers and editors that produced and
maintained the catalogue's written material. I kept in touch professionally
with several former colleagues, and some later worked with me on independent
projects. The dates and scope of this activity belong to its
[role record](#role-2021-middle-full-stack).

The 2022 milestone records the development of the practice within the
institutional and contractual framework of [FOP Oksana
Dubinetska](#fop-oksana-dubinetska). Personnel and working methods carried
across projects. Legal registration and individual contract dates require
separate evidence.

</details>

---

<h2 id="fop-oksana-dubinetska">[C2] FOP Oksana Dubinetska</h2>

<details>
<summary><strong>Legal / contractual frame and institutional derivation</strong></summary>

<br>

<p>
FOP Oksana Dubinetska provides the legal and contractual frame that
enters the BERUF map at the 2022 institutional transition and continues
through the later co-founded systems. Its placement identifies the
institutional branch's intersection with the chronology; its scope
extends across the subsequent roles and systems.
</p>

<p>
The institutional sequence assigns a distinct function to each entity:
FOP Oksana Dubinetska provides the legal and contractual frame; Zhovten
Games constitutes the studio and production system; and IRONCREED
develops within Zhovten Games as its applied IT and engineering practice.
The connection between LEBENSBUND and FOP records the intersection of
shared life and professional activity. Institutional derivation is
specified within the C2 lineage, whose root is FOP Oksana Dubinetska.
</p>

<pre>
FOP OKSANA DUBINETSKA
│
├── LINEAGE
│   └── C2 · institutional root
│
├── TYPE
│   └── legal / contractual frame for independent professional activity
│
├── OWNERSHIP
│   └── Oksana Dubinetska
│
├── MAP ENTRY
│   └── 2022 · Institutional transition
│       intersection with the independent-practice context
│
├── RELATION TO BERUF
│   ├── enters the chronology at the 2022 institutional milestone
│   ├── persists across later roles and systems
│   └── intersects the shared-life axis through
│       <a href="#lebensbund">LEBENSBUND</a> without being owned by it
│
├── INSTITUTIONAL DERIVATION
│   └── [C2] FOP Oksana Dubinetska
│       └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│           studio / production system
│           ├── [C2.1.1] <a href="#interdead-project-map">InterDead</a>
│           │   game project
│           └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
│               applied IT / engineering practice
│
└── REFERENCE
    └── <a href="https://github.com/FOP-Oksana-Dubinetska">GitHub organization</a>
</pre>

</details>

---

<h3 id="hel-symbol">Origin of the Hel symbol</h3>

I originally commissioned the illustration of my wife, Oksana Dubinetska,
as Hel from a hired illustrator for a project of public interest. After I suspended the earlier business activity
in 2022, the image found a continuing use in her
commercial practice as FOP Oksana Dubinetska. In Canon Beruf it also marks
the continuity between my life and work. To me, the image depicts the star
that has guided me through both.

> 「それは君のもの、ああ、わが天使よ。永遠に君のものだ。」

Henri Volokhonsky, *Paradise* (1972), later known as *The Golden City*.
Japanese translation of the quoted line.

---

<h2 id="role-2019-junior-full-stack">2019 · Software Developer — WordPress &amp; WooCommerce</h2>
<a id="role-2019-junior-full-stack-stack"></a>

<details>
<summary><strong>Role details · November 2019–August 2021 · Glenbotal</strong></summary>

<br>

<p>
From November 2019 to August 2021, I worked with Glenbotal
on a WordPress-based subscription-commerce platform for premium spirits.
</p>

<p>
The work combined backend and frontend development with production
responsibility: custom WooCommerce functionality, subscription logic,
implementation from Figma, performance optimization, security hardening,
SEO, localization, and ongoing support. The custom subscription module
served as an alternative to the official paid extension.
</p>

<pre>
ROLE :: SOFTWARE DEVELOPER — WORDPRESS &amp; WOOCOMMERCE
│
├── PERIOD
│   └── November 2019–August 2021
│
├── ENGAGEMENT TYPE
│   └── Contract
│
├── LOCATION
│   └── United Kingdom / Remote
│
├── CONTEXT
│   └── <a href="#glenbotal">Glenbotal</a>
│
├── DESCRIPTION
│   ├── WordPress development
│   ├── WooCommerce development
│   ├── custom subscription logic
│   ├── frontend implementation
│   ├── production maintenance
│   ├── performance optimization
│   ├── security hardening
│   ├── SEO
│   └── localization
│
├── RESPONSIBILITY
│   ├── custom WooCommerce implementation
│   ├── subscription-module development / alternative to official paid extension
│   ├── Figma → frontend implementation
│   ├── production support
│   └── performance / security improvements
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   │
│   └── OVERRIDE
│       ├── ADD  → Figma → frontend implementation
│       ├── ADD  → custom subscription module
│       ├── NOTE → WordPress / WooCommerce were the
│       │          principal production environment
│       └── NOTE → optimization, security, SEO and localization
│                  were production responsibilities rather than
│                  separate global STACKSETs
│
└── ORGANIZATION
    └── <a href="#glenbotal">Glenbotal</a>
</pre>

</details>

<h3 id="glenbotal">Glenbotal</h3>
<a id="glenbotal-stack"></a>

<details>
<summary><strong>Organization context, stack and selected work</strong></summary>

<br>

<p>
Glenbotal is the premium-spirits business for which I developed a
WordPress/WooCommerce subscription-commerce platform.
</p>

<p>
My contract work ran from November 2019 to August 2021 and was performed
remotely for the United Kingdom project. The work covered custom
WooCommerce development, a subscription module as an alternative to the
official paid extension, Figma-driven frontend implementation and
production responsibilities.
</p>

<pre>
Glenbotal
│
├── TYPE
│   └── premium-spirits business / subscription commerce
│
├── ENGAGEMENT PERIOD
│   └── November 2019–August 2021
│
├── ENGAGEMENT TYPE
│   └── Contract
│
├── PROJECT LOCATION
│   └── United Kingdom / Remote
│
├── ENGAGEMENT STATUS · completed / historical
├── RESPONSIBILITY :: SAM
│   ├── Software Developer — WordPress &amp; WooCommerce
│   ├── WordPress / WooCommerce development
│   ├── subscription-commerce implementation
│   ├── frontend implementation
│   ├── optimization / hardening
│   └── production support
│
├── STACK
│   ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
│   ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
│   │
│   └── OVERRIDE
│       ├── ADD  → custom WooCommerce subscription logic
│       ├── ADD  → Figma-driven frontend implementation
│       ├── NOTE → platform-specific optimization,
│       │          security, SEO and localization
│       └── NOTE → technologies not independently documented
│                  for this period are intentionally omitted
│
└── SELECTED WORK
    └── <a href="https://glenbotal.co.uk/">Glenbotal</a>
        premium-spirits subscription-commerce platform
</pre>

</details>

---

<h2 id="development-2018-2019">2018–2019 · Professional Development</h2>

After finishing my work with [Scuba Space](#scuba-space) in September
2018, I focused on learning backend development and PHP. I also gained
trade-related work experience at Carlsberg Ukraine outside software
engineering. My [Glenbotal](#glenbotal) contract began in November 2019.

---

<h2 id="role-2017-project-manager">2017 · Project Manager, Copywriting Team</h2>
<a id="role-2017-project-manager-stack"></a>

<details>
<summary><strong>Role details · October 2017–September 2018 · Scuba Space</strong></summary>

<br>

<p>
From October 2017 to September 2018, I built and operated a copywriting
team across two language tracks, covering recruitment, onboarding,
task distribution, editorial review, coordination, quality control,
and delivery stability.
</p>

<p>
The role was primarily organizational and editorial rather than technical.
I managed a team of more than twenty writers, editors, and contributors
and was responsible for keeping the production process coherent,
consistent, and predictable.
</p>

<pre>
ROLE :: PROJECT MANAGER, COPYWRITING TEAM
│
├── PERIOD
│   └── October 2017–September 2018
│
├── CONTEXT
│   └── <a href="#scuba-space">Scuba Space</a>
│
├── DESCRIPTION
│   ├── team formation
│   ├── recruitment
│   ├── onboarding
│   ├── task distribution
│   ├── editorial review
│   ├── multilingual production
│   ├── quality control
│   └── delivery coordination
│
├── RESPONSIBILITY
│   ├── team of 20+ writers / editors / contributors
│   ├── process stability
│   ├── content consistency
│   ├── production coordination
│   └── timely delivery
│
├── STACK
│   ├── USE → <a href="#stackset-editorial-pm-v1">EDITORIAL-PM@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → this is a process / editorial stack,
│       │          not a software-development stack
│       └── NOTE → specific software tooling is intentionally
│                  omitted until historically verified
│
└── ORGANIZATION
    └── <a href="#scuba-space">Scuba Space</a>
</pre>

</details>

<h3 id="scuba-space">Scuba Space</h3>
<a id="scuba-space-stack"></a>

<details>
<summary><strong>Organization context and editorial-management stack</strong></summary>

<br>

<p>
Scuba Space is the historical contract context attached to the
2017–2018 editorial project-management period.
</p>

<pre>
SCUBA SPACE
│
├── TYPE
│   └── historical organization / contract context
│
├── ENGAGEMENT PERIOD
│   └── October 2017–September 2018
│
├── STATUS
│   └── completed / historical engagement
│
├── RESPONSIBILITY :: SAM
│   ├── Project Manager, Copywriting Team
│   ├── team formation
│   ├── editorial workflow
│   ├── coordination
│   ├── quality control
│   └── delivery stability
│
└── STACK
    ├── USE → <a href="#stackset-editorial-pm-v1">EDITORIAL-PM@1</a>
    │
    └── OVERRIDE
        └── NOTE → organization-level tooling remains omitted
                   unless supported by a historical source
</pre>

</details>

---

<h2 id="role-2015-software-test">2015 · Software Test Engineer</h2>
<a id="role-2015-software-test-stack"></a>

<details>
<summary><strong>Role details · October 2015–September 2017 · uKit</strong></summary>

<br>

<p>
From October 2015 to September 2017, I moved from technical support into
software testing within the same broader product environment, with the
uKit product becoming the primary testing context.
</p>

<p>
The work covered functional testing, bug reproduction, system-behavior
analysis, integration testing, verification, and direct collaboration
with development. This period shifted my perspective from user-facing
support toward product logic, engineering constraints, and systematic
verification.
</p>

<pre>
ROLE :: SOFTWARE TEST ENGINEER
│
├── PERIOD
│   └── October 2015–September 2017
│
├── CONTEXT
│   └── <a href="#ukit">uKit</a>
│
├── DESCRIPTION
│   ├── functional testing
│   ├── bug reproduction
│   ├── system-behavior analysis
│   ├── integration testing
│   ├── verification
│   └── development-team collaboration
│
├── RESPONSIBILITY
│   ├── product-behavior verification
│   ├── reproducible defect reporting
│   ├── integration-level checks
│   └── engineering-feedback loop
│
├── STACK
│   ├── USE → <a href="#stackset-qa-web-v1">QA-WEB@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → specific testing tools are intentionally
│       │          omitted until independently verified
│       └── NOTE → this role marks the transition from
│                  support-oriented diagnosis to systematic QA
│
└── PRODUCT CONTEXT
    └── <a href="#ukit">uKit</a>
</pre>

</details>

<h3 id="ukit">uKit</h3>
<a id="ukit-stack"></a>

<details>
<summary><strong>Product context, QA stack and uCoz continuity</strong></summary>

<br>

<p>
uKit is the product context attached to the 2015–2017 QA period and
continues the broader product environment in which the earlier uCoz
support work took place.
</p>

<pre>
uKIT
│
├── TYPE
│   └── historical product / employment context
│
├── PERIOD
│   └── October 2015–September 2017
│
├── STATUS
│   └── historical
│
├── RELATION
│   └── product-environment continuity with <a href="#ucoz">uCoz</a>
│
├── RESPONSIBILITY :: SAM
│   ├── Software Test Engineer
│   ├── functional / integration testing
│   ├── bug reproduction
│   ├── system-behavior analysis
│   └── verification
│
├── PUBLIC CONTRIBUTION
│   └── <a href="https://ukit.com/help">uKit Knowledge Base</a>
│       product Q&amp;A / support documentation created during the
│       transition from uCoz support into dedicated uKit QA
│
└── STACK
    ├── USE → <a href="#stackset-qa-web-v1">QA-WEB@1</a>
    │
    └── OVERRIDE
        └── NOTE → tooling details remain intentionally narrow;
                   only verified work context is represented
</pre>

</details>

---

<h2 id="role-2015-marriage">2015 · Marriage</h2>

<details>
<summary><strong>Context for the LEBENSBUND continuity line</strong></summary>

<br>

<p>
Marriage appears on the BERUF carrier as a milestone in the allocation
of finite lifetime. It establishes the origin point of
<a href="#lebensbund">LEBENSBUND</a>, an enduring shared-life axis that
continues across several professional periods.
</p>

<p>
The node documents a personal milestone and the emergence of a
continuing life structure. Its function is to record how enduring
personal commitments shape the allocation of time and subsequently
intersect with professional systems while retaining their own scope.
</p>

<pre>
MILESTONE :: MARRIAGE
│
├── EVENT
│   └── 2015 · marriage
│
├── TYPE
│   └── personal milestone / shared-life origin
│
├── CONTEXT
│   └── [C1] <a href="#lebensbund">LEBENSBUND</a> · continuing shared-life structure
│
├── BERUF SEMANTICS
│   ├── consumes and organizes the same finite time resource
│   │   represented by the carrier
│   ├── persists across multiple professional periods
│   └── may intersect with later shared professional systems
│       without becoming an employment node
│
└── STACK
    └── NOT APPLICABLE
        technical STACK / STACKSET rules apply to engineering,
        production, project, and artifact contexts
</pre>

</details>

<h3 id="lebensbund">[C1] LEBENSBUND</h3>

<details>
<summary><strong>Continuity, shared life axis and relation to BERUF</strong></summary>

<br>

<p>
LEBENSBUND represents the enduring shared-life and future-building axis
that begins with the <a href="#role-2015-marriage">Marriage</a> milestone
and continues through family relocation, parenthood with Tykhon, and
the later professional trajectory.
</p>

<p>
It is shown above the carrier because it outlives individual roles and
periods. The later FOP Oksana Dubinetska frame provides a concrete business
and contractual intersection on that line, while LEBENSBUND itself remains
distinct from any single professional or technical structure. The link marks
intersection rather than ownership: the institutional line continues through
FOP Oksana Dubinetska → Zhovten Games → IRONCREED.
</p>

<pre>
LEBENSBUND
│
├── LINEAGE
│   └── C1 · shared-life root
│
├── TYPE
│   └── enduring shared-life / future-building context
│
├── ORIGIN
│   └── <a href="#role-2015-marriage">2015 · Marriage</a>
│
├── STATUS
│   └── active / continuing
│
├── RELATION TO BERUF
│   ├── long-lived structure above the chronological carrier
│   ├── continues through family relocation and parenthood with Tykhon
│   ├── intersects the later business contour through
│   │   <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
│   └── continues alongside later co-founded systems
│
├── FAMILY / SHARED-LIFE COMMITMENTS
│   ├── [C1.1] Family Relocation to Spouse's Home Country
│   └── [C1.2] 2017 · Parenthood · Tykhon
│
├── PROFESSIONAL INTERSECTIONS
│   ├── <a href="#fop-oksana-dubinetska">FOP Oksana Dubinetska</a>
│   ├── <a href="#zhovten-games">Zhovten Games</a>
│   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
│
└── STACK
    └── NOT APPLICABLE
        this node describes a life structure rather than
        a technical or production system
</pre>

</details>

---

<h2 id="role-2011-help-desk">2011 · Technical Help Desk Specialist</h2>
<a id="role-2011-help-desk-stack"></a>

<details>
<summary><strong>Role details · December 2011–October 2015 · uCoz</strong></summary>

<br>

<p>
From December 2011 to October 2015, I worked in technical support at
uCoz, resolving both standard and non-standard user issues and handling
tasks that sometimes required code-level intervention.
</p>

<p>
The work also included Jira-based task handling, communication quality,
internal alignment, technically oriented materials, and selected
layout/content tasks for company projects.
</p>

<pre>
ROLE :: TECHNICAL HELP DESK SPECIALIST
│
├── PERIOD
│   └── December 2011–October 2015
│
├── CONTEXT
│   └── <a href="#ucoz">uCoz</a>
│
├── DESCRIPTION
│   ├── technical support
│   ├── user-issue diagnosis
│   ├── issue reproduction
│   ├── Jira-based task handling
│   ├── code-level troubleshooting
│   ├── communication quality
│   └── technical materials
│
├── RESPONSIBILITY
│   ├── standard / non-standard user cases
│   ├── escalation and reproducibility
│   ├── technically oriented support work
│   └── selected layout / content tasks
│
├── STACK
│   ├── USE → <a href="#stackset-support-web-v1">SUPPORT-WEB@1</a>
│   │
│   └── OVERRIDE
│       ├── NOTE → code-level intervention occurred where required
│       ├── NOTE → selected layout / content work is recorded
│       │          as responsibility rather than promoted to
│       │          WEB-FULLSTACK@1
│       └── NOTE → later hosting / infrastructure competencies
│                  are not projected backward onto this period
│
└── ORGANIZATION
    └── <a href="#ucoz">uCoz</a>
</pre>

</details>

<h3 id="ucoz">uCoz</h3>
<a id="ucoz-stack"></a>

<details>
<summary><strong>Organization context and support stack</strong></summary>

<br>

<p>
uCoz is the historical company and product environment attached to the
2011–2015 technical-support period and the earlier side of the transition
into the later uKit QA role.
</p>

<pre>
uCOZ
│
├── TYPE
│   └── historical company / product environment
│
├── PERIOD :: SAM
│   └── December 2011–October 2015
│
├── STATUS
│   └── historical
│
├── RESPONSIBILITY :: SAM
│   ├── Technical Help Desk Specialist
│   ├── technical support
│   ├── diagnostics / reproduction
│   ├── Jira-based task flow
│   └── code-level troubleshooting where required
│
├── SELECTED RECORD
│   └── <a href="https://blog.ucoz.ru/blog/uhackathon_v_ucoz/2015-08-27-391">2015 · Closed uHackathon / uTeam</a>
│       cross-functional internal hackathon participation during
│       the technical-support period
│
├── STACK
│   ├── USE → <a href="#stackset-support-web-v1">SUPPORT-WEB@1</a>
│   │
│   └── OVERRIDE
│       └── NOTE → only historically supported technologies
│                  and responsibilities are represented
│
└── CONTINUITY
    └── <a href="#ukit">uKit</a>
        later QA / product-testing context
</pre>

</details>

---

<h2 id="education">Education</h2>

<p>Completed secondary education.</p>

<p><strong>Practice-Based Engineering Education &amp; Independent Study</strong> · December 2011–September 2017</p>

<p>Started working at 17, learning through corporate environments, technical literature, research, and experimentation. Software engineering allows knowledge to be tested through professional practice. With local IT curricula lagging behind industry developments and no employer ever asking about my formal education, this path became a natural choice.</p>

<p><strong>Intellectual Foundations</strong></p>

- Robert C. Martin, *Clean Code* — efficiency reminiscent of DOOM's UAC: digging towards Hell as efficiently as possible.
- Donald Knuth, *The Art of Computer Programming* and other works — breadth of thought and understanding the nature of one's working material.
- Abelson &amp; Sussman, *SICP* — abstraction and the nature of computation.
- Dijkstra's writings and historical computing research.

Discussing the book GoF alone would require citing at least three existing articles by other authors. I may later add an annotated bibliography to this repository.

---

<h2 id="documentary-archive">Documentary Evidence</h2>

<p>The collection of historical documentary evidence is ongoing. The materials below represent the evidence collected and cleared for publication to date; further records may be added as they are recovered and reviewed.</p>

<!-- BEGIN GENERATED: DOCUMENTARY EVIDENCE -->
| Career context | Documentary record | PDF Edition |
| ------------- | ----------------- | ------ |
| **Professional & Project Records** |  |  |
| [uCoz](#ucoz) · [uKit](#ukit) | [uCoz / uLearn — Professional Experience Record](#evidence-ucoz-ulearn) | [PDF](https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/evidence/2011/ucoz-ulearn.pdf) |
| [Scuba Space](#scuba-space) | [Scuba Space — Project Record](#evidence-scuba-space) | [PDF](https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/evidence/2017/scuba-space.pdf) |
| [Glenbotal](#glenbotal) | [Glenbotal — Project Record](#evidence-glenbotal) | [PDF](https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/evidence/2019/glenbotal.pdf) |
| **Historical Feedback** |  |  |
| [Scuba Space](#scuba-space) · [Independent activity](#russia-independent-work) | [Scuba Space — Historical Team Feedback](#evidence-scuba-space) | [PDF](https://github.com/pan-canon/pan-canon/blob/main/publication/releases/en/evidence/2017/scuba-space-team-feedback.pdf) |
| **Professional Recommendations & References** |  |  |
| [Freelance](#freelance) · [FOP Oksana Dubinetska](#fop-oksana-dubinetska) · [IRONCREED](#ironcreed) | [Recommendations and reference readiness](#professional-recommendations) | — |
<!-- END GENERATED: DOCUMENTARY EVIDENCE -->

<h3 id="evidence-ucoz-ulearn">uCoz / uLearn</h3>

The uLearn examples illustrate newsletter layout work. The January 2016
newsletter dates from the QA period. The role dates and individual work
described in the record come from the author's account. A former colleague's
consent covers direct confirmation in the agreed circumstances.

<h3 id="evidence-scuba-space">Scuba Space</h3>

The project record covers the service and the author's October 2017–September
2018 account. The 2019 public reference documents the product. A secondary
register places the Cypriot company's registration in April 2018. The
contracting party remains unconfirmed. The team feedback was collected on
6–9 November 2018 and concerns earlier editorial
collaboration, including some work outside Scuba Space. The relation to
later independent work concerns recurring collaborators. Attribution and
permission to reproduce original material are assessed by item.

<h3 id="evidence-glenbotal">Glenbotal</h3>

The project record uses the Glenbotal trade name for the author's
November 2019–August 2021 engagement. The UK corporate register dates the
company's incorporation to November 2020. Identifying the specific
contracting party requires separate evidence.

<h3 id="professional-recommendations">Professional Recommendations &amp; References</h3>

Professional recommendations use Evidence links to the work they concern.
The acknowledgement identifies the original recipient, the contributor whose
work is described and any relevant contractual context. The approved source
text is reproduced in its original language when included in an edition.
A translation is a separately identified editorial contribution.

[Recommendations on Sam Starling’s LinkedIn profile](https://www.linkedin.com/in/pan-canon/details/recommendations/).

The [uCoz / uLearn record](#evidence-ucoz-ulearn) documents reference readiness
and the scope of consent for direct confirmation of experience.

<!-- BEGIN GENERATED: PROFESSIONAL RECOMMENDATIONS -->
<!-- canon-beruf:recommendations -->
<!-- END GENERATED: PROFESSIONAL RECOMMENDATIONS -->

<h3 id="evidence-methodology">Evidence Methodology</h3>

Each Evidence relation connects a professional claim to a source and records
the nature of the document, its provenance, how much of the claim it supports,
its publication rights, the version under review and the author's acceptance.
A historical fact, an author's statement, a technical verification result and a
third-party recommendation each retain their own evidentiary scope. Permission
to publish and acceptance of the assembled edition are separate decisions.


---

<a id="completed-work"></a>
<h2 id="selected-work">Selected Projects &amp; Artifacts</h2>
<a id="project-interdead"></a>
<a id="project-elaris-process-optimization"></a>
<a id="project-unae"></a>
<a id="elaris-volunteer"></a>
<a id="project-hmap"></a>
<a id="artifact-ukit-kb"></a>
<a id="artifact-psyframework"></a>
<a id="artifact-request-log"></a>
<a id="record-wordpress-profile"></a>
<a id="artifact-safe-blind-zones"></a>
<a id="artifact-code-constitution"></a>
<a id="artifact-literate-programming"></a>
<a id="artifact-prompt-literate"></a>
<a id="artifact-canon-horror"></a>
<a id="artifact-zg-journal-template"></a>

<p>
The BERUF carrier records where time was invested. This section is a selected
cross-index of projects, durable artifacts, and public professional records
that remain useful as evidence after that investment.
</p>

<p>
A <strong>project</strong> is an independently identifiable undertaking and
may be active or completed. An <strong>artifact</strong> is a bounded durable
output — software, documentation, a publication, a methodology, a pipeline,
a build, or a released prototype. A <strong>public record</strong> documents
professional participation or release identity without being treated as an
artifact in its own right.
</p>

<p>
Every entry remains attached to its originating role, organization, project,
or system. Status belongs to the entry itself: an active project can contain
released artifacts, and a historical role can leave public artifacts that
remain available.
</p>

<p>
<strong>Volunteer engineering engagement · Elaris Studio Games · October 2026–present.</strong>
Following the completed process-optimization engagement, I contribute as
Software Engineer — Game Systems &amp; Unity (C#) to the preparation of
Whispers of Ash and Fern for beta. The scope includes architecture,
gameplay and narrative systems, UI and asset integration, automated verification,
build automation, and WebGL and Android delivery. This engagement includes the
first game integration of <a href="#project-unae">UNAE</a>.
</p>

<a id="completed-projects"></a>
<a id="selected-projects"></a>
<a id="completed-artifacts"></a>
<a id="selected-artifacts"></a>
<a id="public-records"></a>
<details>
<summary><strong>4 selected projects · 11 selected artifacts · 2 public records</strong></summary>

<br>

<pre>
SELECTED WORK
│
├── PROJECTS
│   │
│   ├── <a href="https://zhovten.games/projects/interdead">InterDead</a>
│   │   │
│   │   ├── TYPE
│   │   │   └── active game project / narrative horror system
│   │   │
│   │   ├── ORIGIN
│   │   │   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
│   │   │
│   │   ├── STATUS
│   │   │   └── active development
│   │   │
│   │   └── INTERNAL MAP
│   │       └── <a href="#interdead-project-map">architecture, runtimes and research contours</a>
│   │
│   ├── 004 · Process Optimization — Elaris Studio Games
│   │   │
│   │   ├── TYPE
│   │   │   └── completed consulting project
│   │   │
│   │   ├── PERIOD
│   │   │   └── October 2025–October 2026
│   │   │
│   │   ├── CONTEXT
│   │   │   └── Elaris Studio Games
│   │   │
│   │   ├── SCOPE
│   │   │   ├── task decomposition
│   │   │   ├── backlog structuring
│   │   │   ├── phase planning
│   │   │   ├── risk identification
│   │   │   ├── acceptance criteria
│   │   │   └── workflow stabilization
│   │   │
│   │   ├── RESULT
│   │   │   └── a more explicit and predictable development workflow
│   │   │       during a period of organizational difficulty
│   │   │
│   │   └── STACK
│   │       ├── USE → <a href="#stackset-process-optimization-v1">PROCESS-OPTIMIZATION@1</a>
│   │       └── OVERRIDE
│   │           └── NOTE → project-management tooling is omitted
│   │                      where it is not independently documented
│
│   ├── <a href="https://zhovten.games/projects/unae/">011 · UNAE — Universal Narrative &amp; Adventure Engine</a>
│   │   │
│   │   ├── CONTEXT
│   │   │   └── Zhovten Games · October 2026–present
│   │   ├── TYPE
│   │   │   └── reusable C# engine for narrative adventures and visual novels
│   │   ├── ARCHITECTURE
│   │   │   ├── Ink · authoritative narrative logic and progression
│   │   │   ├── portable C# core · game mechanics, state and execution contracts
│   │   │   └── Unity · presentation and platform integration
│   │   ├── METHOD
│   │   │   └── SPIDER, Code Constitution and WARDEN automated verification
│   │   └── FIRST GAME INTEGRATION
│   │       └── <a href="https://zhovten.games/projects/whispers-of-ash-and-fern/">Whispers of Ash and Fern</a>
│   │           collaborative engineering with Elaris Studio Games
│   │
│   └── <a href="https://github.com/FOP-Oksana-Dubinetska/horizontal-manifestation-map">Horizontal Manifestation Map (HMAP)</a>
│       │
│       ├── TYPE
│       │   └── C++ learning and architecture-planning project
│       │
│       ├── PERIOD
│       │   └── begun in 2026
│       │
│       ├── CONTEXT
│       │   └── independent C++ and WebAssembly practice
│       │
│       └── STACK
│           └── <a href="#stackset-cpp-status">C++20 core / native CLI / WebAssembly projection</a>
│
├── PUBLIC RECORDS
│   │
│   ├── <a href="https://blog.ucoz.ru/blog/uhackathon_v_ucoz/2015-08-27-391">2015 · Closed uHackathon / uTeam</a>
│   │   │
│   │   ├── ORIGIN
│   │   │   └── <a href="#ucoz">uCoz</a>
│   │   │
│   │   ├── TYPE
│   │   │   └── internal cross-functional hackathon participation
│   │   │
│   │   ├── CONTEXT
│   │   │   └── technical-support period; competition alongside
│   │   │       programmers, managers and designers
│   │   │
│   │   └── STATUS
│   │       └── historical public event record
│   │
│   └── <a href="https://profiles.wordpress.org/ironcreed/">WordPress.org · IRONCREED profile</a>
│       │
│       ├── ORIGIN
│       │   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
│       │
│       ├── TYPE
│       │   └── public engineering / release identity surface
│       │
│       ├── STATUS
│       │   └── active
│       │
│       └── RELATION
│           └── public directory identity for released WordPress work
│
└── ARTIFACTS
    │
    ├── <a href="https://ukit.com/help">uKit Knowledge Base</a>
    │   │
    │   ├── ORIGIN
    │   │   └── <a href="#ukit">uKit</a> product environment
    │   │
    │   ├── TYPE
    │   │   └── product knowledge-base / support documentation contribution
    │   │
    │   ├── STATUS
    │   │   └── historical contribution / public help surface
    │   │
    │   └── RESULT
    │       └── product Q&amp;A / help content created before the
    │           transition into dedicated uKit software testing
    │
    ├── <a href="#glenbotal">Glenbotal subscription platform</a>
    │   │
    │   ├── ORIGIN
    │   │   └── <a href="#role-2019-junior-full-stack">November 2019–August 2021 · WordPress engineering contract</a>
    │   │
    │   ├── TYPE
    │   │   └── production web / subscription-commerce platform
    │   │
    │   ├── STATUS
    │   │   └── historical contribution / public selected-work reference
    │   │
    │   ├── RESULT
    │   │   ├── custom WooCommerce subscription logic
    │   │   ├── Figma-driven frontend implementation
    │   │   ├── performance / security work
    │   │   └── SEO / localization / production support
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
    │       ├── USE → <a href="#stackset-wordpress-web-v1">WORDPRESS-WEB@1</a>
    │       └── OVERRIDE
    │           ├── ADD  → custom subscription module
    │           └── NOTE → implementation details remain scoped
    │                      to the historical Glenbotal contract
    │
    ├── <a href="https://zhovten.games/projects/psyframework/">PsyFramework</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a> / InterDead research support
    │   │
    │   ├── TYPE
    │   │   └── browser prototype / research tooling for player psyche mechanics
    │   │
    │   ├── STATUS
    │   │   └── public prototype / maintained project
    │   │
    │   └── REFERENCE
    │       └── <a href="https://github.com/Zhovten-Games/PsyFramework">GitHub repository</a>
    │
    ├── <a href="https://zhovten.games/projects/safe-blind-zones-live-tester/">Safe / Blind Zones — Live Tester</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
    │   │
    │   ├── TYPE
    │   │   └── browser-based interface utility
    │   │
    │   ├── STATUS
    │   │   └── released / active project
    │   │
    │   ├── RESULT
    │   │   ├── recalculates safe / blind / inner zones
    │   │   ├── device presets and orientation switching
    │   │   ├── layered visual preview
    │   │   ├── PNG export
    │   │   └── UA / EN interface
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-web-fullstack-v1">WEB-FULLSTACK@1</a>
    │       └── OVERRIDE
    │           ├── REMOVE → PHP
    │           ├── REMOVE → SQL
    │           ├── REMOVE → REST APIs / Webhooks
    │           ├── ADD    → browser-only JavaScript runtime
    │           ├── ADD    → client-side i18n
    │           └── ADD    → PNG export
    │
    ├── <a href="https://wordpress.org/plugins/ironcreed-request-log/">IRONCREED Request Log</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
    │   │
    │   ├── TYPE
    │   │   └── WordPress plugin / request-observation tool
    │   │
    │   ├── STATUS
    │   │   └── published in the WordPress.org Plugin Directory / maintained
    │   │       public SVN release v1.0.0 · 2026-09-22
    │   │
    │   └── RESULT
    │       └── structured logging for requests that reach WordPress,
    │           with bounded retention and optional read-only provider import
    │
    ├── <a href="https://github.com/FOP-Oksana-Dubinetska/code-constitution">Code Constitution: Software Architecture as a Normative Order</a>
    │   │
    │   ├── ORIGIN
    │   │   ├── [C2.1] <a href="#zhovten-games">Zhovten Games</a> research
    │   │   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a> adaptation
    │   │
    │   ├── TYPE
    │   │   └── research publication / governance model / repository
    │   │
    │   ├── STATUS
    │   │   └── released / maintained
    │   │
    │   ├── RESULT
    │   │   └── explicit model for project rules, authority,
    │   │       canonical sources, architectural constraints,
    │   │       change procedures and verification evidence
    │   │
    │   ├── REFERENCE
    │   │   ├── DOI → <a href="https://doi.org/10.5281/zenodo.21894242">10.5281/zenodo.21894242</a>
    │   │   └── <a href="https://web.zhovten.games/en/series/the-constitution-that-runs">The Constitution That Runs</a>
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
    │       ├── USE → <a href="#stackset-engineering-governance-v1">ENGINEERING-GOVERNANCE@1</a>
    │       └── OVERRIDE
    │           └── ADD → DOI-backed public research artifact
    │
    ├── <a href="https://github.com/Zhovten-Games/literate-programming">Literate Programming: Donald Knuth, WEB, and Contemporary Workflows</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a> research
    │   │
    │   ├── TYPE
    │   │   └── methodological research publication / repository
    │   │
    │   ├── STATUS
    │   │   └── released / research track maintained
    │   │
    │   ├── RESULT
    │   │   └── reconstruction of literate-programming principles
    │   │       through WEB and contemporary reproducible workflows,
    │   │       including LLM-assisted development as a boundary case
    │   │
    │   ├── REFERENCE
    │   │   └── DOI → <a href="https://doi.org/10.5281/zenodo.20608558">10.5281/zenodo.20608558</a>
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
    │       └── OVERRIDE
    │           └── NOTE → Prompt-Literate Workflow emerged as
    │                      a separately published applied method
    │
    ├── <a href="https://github.com/IRONCREED/prompt-literate-workflow">Prompt-Literate Workflow</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1.2] <a href="#ironcreed">IRONCREED</a>
    │   │
    │   ├── TYPE
    │   │   └── engineering methodology / repository
    │   │
    │   ├── STATUS
    │   │   └── published / development on hold
    │   │
    │   ├── RESULT
    │   │   └── bounded human-authored workflow for LLM-assisted
    │   │       generation, review, testing and traceable acceptance
    │   │
    │   ├── REFERENCE
    │   │   └── DOI → <a href="https://doi.org/10.5281/zenodo.20684079">10.5281/zenodo.20684079</a>
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-llm-engineering-v1">LLM-ENGINEERING@1</a>
    │       └── OVERRIDE
    │           └── NOTE → method artifact rather than application runtime
    │
    ├── Canon Horror Series
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1] <a href="#zhovten-games">Zhovten Games</a>
    │   │
    │   ├── TYPE
    │   │   └── connected research / working-paper corpus
    │   │
    │   ├── STATUS
    │   │   └── published corpus / active series
    │   │
    │   ├── RESULT
    │   │   └── research on language, perception and media channels
    │   │       as systems of vulnerability in horror / science fiction
    │   │
    │   ├── REFERENCE
    │   │   └── DOI → <a href="https://doi.org/10.5281/zenodo.19773963">10.5281/zenodo.19773963</a>
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
    │       └── OVERRIDE
    │           ├── ADD → Markdown + YAML
    │           ├── ADD → Pandoc
    │           └── ADD → XeLaTeX
    │
    ├── <a href="https://github.com/Zhovten-Games/zg-journal-template">ZG Journal Template</a>
    │   │
    │   ├── ORIGIN
    │   │   └── [C2.1] Zhovten Games publishing / Canon Horror pipeline
    │   │
    │   ├── TYPE
    │   │   └── reproducible publishing pipeline / repository
    │   │
    │   ├── STATUS
    │   │   └── released / maintained
    │   │
    │   ├── RESULT
    │   │   └── Markdown + YAML → Pandoc → XeLaTeX workflow
    │   │       for typography-controlled PDF with global or
    │   │       sectioned bibliography modes
    │   │
    │   └── STACK
    │       ├── USE → <a href="#stackset-research-publishing-v1">RESEARCH-PUBLISHING@1</a>
    │       └── OVERRIDE
    │           ├── ADD → Pandoc 3.1.x
    │           ├── ADD → pandoc-crossref 0.3.16.x
    │           ├── ADD → XeLaTeX / TeX Live 2024+
    │           ├── ADD → PowerShell 7.4+
    │           └── ADD → custom LaTeX classes / style layers
    │
    └── <a href="#interdead-proto">InterDeadProto / NOIR</a>
        │
        ├── ORIGIN
        │   └── [C2.1.1] <a href="#interdead-project-map">InterDead</a>
        │
        ├── TYPE
        │   └── released narrative-driven interface prototype
        │
        ├── STATUS
        │   └── released prototype / active development
        │
        ├── RESULT
        │   └── playable concept space for narrative loops,
        │       UX experiments, system experiments and host integration
        │
        └── STACK
            ├── USE → <a href="#stackset-node-tooling-v1">NODE-TOOLING@1</a>
            ├── USE → <a href="#stackset-web-delivery-v1">WEB-DELIVERY@1</a>
            └── OVERRIDE
                ├── ADD  → browser-native ES6 modules
                ├── ADD  → Local Build Lab
                ├── ADD  → Cloudflare deployment target
                └── ADD  → itch.io deployment target
</pre>

</details>

---

<h2 id="external-participation">Competitions &amp; Collaborative Events</h2>

<p>
Team competitions and collaborative events complement the role history
and selected work. Entries connect each event with its professional context
and published record.
</p>

<a id="record-uhackathon"></a>
<details>
<summary><strong>2015 · uCoz uHackathon · team participation</strong></summary>

<br>

<pre>
COMPETITIONS &amp; COLLABORATIVE EVENTS
│
└── <a href="https://blog.ucoz.ru/blog/uhackathon_v_ucoz/2015-08-27-391">2015 · uCoz uHackathon</a>
    │
    ├── ORIGIN
    │   └── <a href="#ucoz">uCoz · technical-support period</a>
    │
    ├── FORMAT
    │   └── internal cross-functional team competition / 24 hours
    │
    ├── PARTICIPATION
    │   └── team participant during the uCoz technical-support period
    │
    └── EVIDENCE
        └── the company article documents the 24-hour event,
            cross-functional teams and remote participation
</pre>

</details>




<h2 id="stack-model">Stack Model</h2>

<p>
A <strong>STACKSET</strong> defines a reusable canonical bundle of
technologies, methods, platforms, runtimes or production practices. Each
node references the applicable bundles through <strong>USE</strong> and
specifies contextual differences through <strong>OVERRIDE</strong>.
</p>

<p>
The resulting <strong>STACK</strong> is contextual: it is the combination
of all referenced STACKSETs after local overrides have been applied.
</p>

<details>
<summary><strong>STACK / STACKSET rules, overrides and versioning</strong></summary>

<br>

<pre>
STACK MODEL

STACK
│
├── USE
│   ├── STACKSET-A@1
│   ├── STACKSET-B@1
│   └── ...
│
└── OVERRIDE
    ├── ADD       → local component not present in referenced sets
    ├── REMOVE    → inherited component not used in this context
    ├── REPLACE   → explicit substitution of one component
    └── NOTE      → contextual qualification without changing membership

EFFECTIVE STACK
    = USE(STACKSET...)
    + ADD
    - REMOVE
    + REPLACE
    + NOTE
</pre>

<h3 id="stack-rules">Stack Rules</h3>

<p>
STACKSETs normalize recurrent technical contexts. A canonical bundle
represents either an engineering environment shared by several independent
contexts or a stable production discipline with sufficient internal
structure to constitute a reusable unit.
</p>

<pre>
STACKSET CREATION RULE

CREATE STACKSET when
│
├── the same coherent stack recurs across multiple contexts
│
└── OR
    the set represents a stable engineering / production discipline

KEEP AS OVERRIDE when
│
├── the technology is specific to one project or artifact
├── the component merely modifies a broader reusable stack
└── there is not yet enough stable context to define the bundle

COMPOSITION OVER INHERITANCE

preferred:

Node
├── USE → STACKSET-A@1
├── USE → STACKSET-B@1
└── OVERRIDE
    └── local differences

avoid:

STACK-A
└── STACK-B
    └── STACK-C
        └── PROJECT-SPECIFIC-STACK
</pre>

<p>
Overrides are intentionally explicit. They prevent a reusable STACKSET
from being duplicated merely because one project adds, removes, or
substitutes a small number of components.
</p>

<pre>
OVERRIDE RULES

ADD
│
└── introduces a component that belongs only to this context

REMOVE
│
└── explicitly excludes a component inherited through USE

REPLACE
│
└── records a real substitution rather than pretending that
    both inherited and replacement technologies were used

NOTE
│
└── qualifies scope, responsibility, maturity, or usage without
    changing the effective membership of the stack

EXAMPLE

InterDeadCore
│
└── STACK
    ├── USE → TYPESCRIPT-APPLICATION@1
    ├── USE → NODE-TOOLING@1
    ├── USE → HEXAGONAL-SYSTEMS@1
    │
    └── OVERRIDE
        ├── ADD  → @interdead/identity-core
        ├── ADD  → @interdead/efbd-scale
        ├── ADD  → @interdead/framework
        └── NOTE → web-side shared domain packages;
                   not the C++ Game Core
</pre>

<p>
STACKSET versions preserve the integrity of historical technical
records. Once a role, project or artifact depends on a version, a material
change requires a new version; the earlier definition remains available
to the contexts that reference it.
</p>

<pre>
VERSIONING RULE

STACKSET@1
│
└── frozen once historical contexts depend on it

material change
│
└── create STACKSET@2

local difference
│
└── keep STACKSET@1 + OVERRIDE
</pre>

</details>

<h3 id="stackset-registry">STACKSET Registry</h3>

| Category | Canonical bundles |
| --- | --- |
| Foundations and runtimes | <a id="stackset-support-web-v1"></a>`SUPPORT-WEB@1`<br><a id="stackset-qa-web-v1"></a>`QA-WEB@1`<br><a id="stackset-editorial-pm-v1"></a>`EDITORIAL-PM@1`<br><a id="stackset-web-fullstack-v1"></a>`WEB-FULLSTACK@1`<br><a id="stackset-node-tooling-v1"></a>`NODE-TOOLING@1`<br><a id="stackset-typescript-application-v1"></a>`TYPESCRIPT-APPLICATION@1`<br><a id="stackset-unix-ops-v1"></a>`UNIX-OPS@1`<br><a id="stackset-windows-automation-v1"></a>`WINDOWS-AUTOMATION@1` |
| Platforms and delivery | <a id="stackset-wordpress-web-v1"></a>`WORDPRESS-WEB@1`<br><a id="stackset-web-delivery-v1"></a>`WEB-DELIVERY@1`<br><a id="stackset-cloudflare-web-v1"></a>`CLOUDFLARE-WEB@1`<br><a id="stackset-containers-virtualization-v1"></a>`CONTAINERS-VIRTUALIZATION@1` |
| Architecture and methods | <a id="stackset-hexagonal-systems-v1"></a>`HEXAGONAL-SYSTEMS@1`<br><a id="stackset-game-systems-v1"></a>`GAME-SYSTEMS@1`<br><a id="stackset-process-optimization-v1"></a>`PROCESS-OPTIMIZATION@1`<br><a id="stackset-research-publishing-v1"></a>`RESEARCH-PUBLISHING@1`<br><a id="stackset-engineering-governance-v1"></a>`ENGINEERING-GOVERNANCE@1`<br><a id="stackset-llm-engineering-v1"></a>`LLM-ENGINEERING@1` |

<details>
<summary><strong>STACKSET definitions</strong></summary>

<br>

<pre>
SUPPORT-WEB@1
│
├── technical support
├── web-platform diagnostics
├── issue reproduction
├── Jira-based task flow
├── code-level troubleshooting
├── user communication
└── technical documentation

QA-WEB@1
│
├── functional testing
├── bug reproduction
├── system-behavior analysis
├── integration testing
├── verification
└── development-team collaboration

EDITORIAL-PM@1
│
├── recruitment
├── onboarding
├── task distribution
├── editorial review
├── team coordination
├── quality control
├── multilingual workflow
└── delivery control

WEB-FULLSTACK@1
│
├── HTML / CSS
├── JavaScript ES6+
├── PHP
├── SQL
├── REST APIs / Webhooks
└── Git

NODE-TOOLING@1
│
├── Node.js
├── JavaScript ES6+
├── ESM / CommonJS modules
├── CLI tooling
├── filesystem automation
├── build / transformation scripts
└── repository automation

TYPESCRIPT-APPLICATION@1
│
├── TypeScript
├── static typing
├── typed contracts
├── modular packages
├── type checking
└── TypeScript → JavaScript build flow

UNIX-OPS@1
│
├── Linux
├── BSD / Unix-like systems
├── Bash
├── SSH
├── deployment / administration
├── TCP/IP configuration
└── firewall / network configuration

WINDOWS-AUTOMATION@1
│
├── PowerShell
├── Windows shell automation
├── filesystem / repository tooling
├── Git workflow automation
└── local development environment scripting

WORDPRESS-WEB@1
│
├── WordPress
├── WooCommerce
├── custom plugin / module development
├── theme / frontend integration
└── production maintenance

WEB-DELIVERY@1
│
├── build processes
├── deployment
├── infrastructure integration
├── CI / CD
└── production verification

CLOUDFLARE-WEB@1
│
├── Cloudflare Pages
├── Cloudflare Workers
├── D1
├── KV
└── edge deployment

CONTAINERS-VIRTUALIZATION@1
│
├── Docker
├── VirtualBox
└── Hyper-V

HEXAGONAL-SYSTEMS@1
│
├── Hexagonal Architecture
├── Ports &amp; Adapters
├── dependency inversion
├── domain / infrastructure separation
├── replaceable adapters
└── explicit system boundaries

GAME-SYSTEMS@1
│
├── gameplay systems
├── narrative systems
├── technical design
├── prototyping
├── quest / progression logic
├── dependency / state modeling
└── project-system architecture

PROCESS-OPTIMIZATION@1
│
├── task decomposition
├── backlog structuring
├── phase planning
├── risk identification
├── acceptance criteria
└── workflow stabilization

RESEARCH-PUBLISHING@1
│
├── research
├── technical writing
├── documentation
├── reproducible publishing
└── research-to-engineering transfer

ENGINEERING-GOVERNANCE@1
│
├── architectural constraints
├── canonical-source discipline
├── documented development rules
├── review / verification
├── repository licensing policy
└── controlled change procedures

LLM-ENGINEERING@1
│
├── bounded task decomposition
├── explicit prompt contracts
├── human-authored planning
├── review / tests / smoke checks
└── traceable acceptance
</pre>

</details>

<h3 id="stackset-cpp-status">C++ Runtime Formalization</h3>

<details>
<summary><strong>C++ practice and InterDead runtime normalization</strong></summary>

<br>

<p>
C++20 is an active game-runtime technology within InterDead.
The independent C++ Game Core is being formalized as a distinct
engineering contour. Its reusable STACKSET remains pending the
definition of a sufficiently stable implementation environment.
</p>

<p>
<a href="https://github.com/FOP-Oksana-Dubinetska/horizontal-manifestation-map">Horizontal Manifestation Map (HMAP)</a>
is a separate practical C++ learning and architecture-planning project begun in 2026.
Its C++20 core supports a native CLI and a WebAssembly projection with a TypeScript
interface. The implementation uses CMake, Ninja, Emscripten, Catch2 and CTest.
HMAP records intentions, components, contracts and their relations; it provides
practical experience in C++ and WebAssembly outside the InterDead runtime contour.
</p>

<p>
The stack model records verified technical contexts. The planned InterDead C++ runtime STACKSET
therefore requires an account of the implemented runtime environment:
build system, tests, dependency model, WebAssembly boundary, Unreal
adapter, runtime contracts and associated tooling. These components
establish the scope and evidential basis of the canonical bundle.
</p>

<pre>
INTERDEAD C++ STATUS

C++
│
├── current status
│   └── active game-runtime development
│
├── known architectural position
│   ├── Scenario
│   │   └── separate linguistic source
│   │
│   └── C++ Game Core
│       ├── Unreal        → projection / adapter
│       └── Web / WASM    → projection / adapter
│
└── STACKSET status
    └── NOT YET DEFINED
        │
        ├── build system not fixed here
        ├── test stack not fixed here
        ├── dependency model not fixed here
        ├── WASM boundary still belongs to runtime design
        └── Unreal integration should be described from
            the implemented adapter rather than assumed

FUTURE

when the implementation contour is stable:

CXX-GAME-RUNTIME@1
│
├── C++
├── build system
├── testing
├── dependency / package model
├── WebAssembly boundary
├── Unreal adapter boundary
└── runtime-specific tooling
</pre>

<p>
Normalization requires a concrete, reusable technical context.
During runtime formalization, C++ remains documented at project level
or through a local OVERRIDE where its use in a particular artifact
has already been established.
</p>

</details>

<h2 id="publication-chronicle">Publication Chronicle</h2>

<p>Titles of non-English publications are translated for this edition; linked originals retain their original language. The social chronology records confirmed public posts; it is distinct from the research and software bibliography.</p>

<p>
The research record follows the thematic structure of the
<a href="https://github.com/Zhovten-Games/InterDeadReferenceLibrary/tree/main/research">InterDead Reference Library</a>.
The 2026 bibliography records identified research publications, methodological derivatives and
practical applications. The publication year is used where a precise date has not
been established in the verified source record. This register is cumulative and
will be extended as additional public records are verified.
</p>

<details>
<summary><strong>Research lineages · 2026</strong></summary>

<br>

<pre>
RESEARCH :: 2026
│
├── Language, perception and horror
│   ├── <a href="https://doi.org/10.5281/zenodo.19773963">Canon Horror Series: Language as Infection</a>
│   │   and the Systems of Horror
│   └── <a href="https://web.zhovten.games/en/research/from-body-to-signal">From Body to Signal</a> · public adaptation
│
├── Literate Programming and software archaeology
│   ├── <a href="https://doi.org/10.5281/zenodo.20608558">Literate Programming: Donald Knuth, WEB,</a>
│   │   and Contemporary Workflows
│   ├── <a href="https://web.zhovten.games/en/programming/why-documentation-matters">Why Documentation Matters</a> · public adaptation
│   ├── <a href="https://zenodo.org/records/20684079">Prompt-Literate Workflow</a> · development on hold
│   └── Practical derivatives and related methods
│       ├── <a href="#project-hmap">HMAP</a>
│       └── SPIDER
│
└── Constitutional engineering
    ├── <a href="https://doi.org/10.5281/zenodo.21894242">Code Constitution: Software Architecture</a>
    │   as a Normative Order
    └── <a href="https://web.zhovten.games/en/series/the-constitution-that-runs">The Constitution That Runs</a>
</pre>

<p>
Code Constitution develops a constitutional approach to software architecture
and AI-assisted engineering. Related constitutional principles are also implemented
in <a href="https://github.com/github/spec-kit">GitHub's Spec Kit</a> for specification-driven development.
Prompt-Literate Workflow remains a published methodological work; further development
is currently on hold following the transition to Code Constitution and more flexible
approaches to AI-assisted software engineering.
</p>

</details>

<details>
<summary><strong>Engineering publications and software releases · 2026</strong></summary>

<br>

<pre>
ENGINEERING :: 2026
│
├── 2026-09-22 · Software release
│   └── <a href="https://wordpress.org/plugins/ironcreed-request-log/">IRONCREED Request Log</a> · v1.0.0
│       <a href="https://profiles.wordpress.org/ironcreed/">WordPress.org release record</a> · SVN r3706571
│
├── 2026-09-02 · Public site editions (revision date)
│   ├── <a href="https://web.zhovten.games/en/research/from-body-to-signal">From Body to Signal:</a>
│   │   How Horror Relocated Fear into the Systems of Perception · v1.1
│   ├── <a href="https://web.zhovten.games/en/programming/why-documentation-matters">Why Documentation Matters:</a>
│   │   How a Decision Outlives Its Author · v1.1
│   └── <a href="https://web.zhovten.games/en/series/the-constitution-that-runs">The Constitution That Runs</a> · v1.2 · 7/7
│       ├── <a href="https://web.zhovten.games/en/research/connect-america-how-article-vii-bootstraps-a-republic">VII · Connect America</a>
│       │   How Article VII Bootstraps a Republic
│       ├── <a href="https://web.zhovten.games/en/research/what-america-trusts-how-article-vi-assembles-the-supreme-order">VI · What America Trusts</a>
│       │   How Article VI Assembles the Supreme Order
│       ├── <a href="https://web.zhovten.games/en/research/update-america-how-article-v-changes-the-constitutional-kernel">V · Update America</a>
│       │   How Article V Changes the Constitutional Kernel
│       ├── <a href="https://web.zhovten.games/en/research/link-america-how-article-iv-turns-the-states-into-a-federal-network">IV · Link America</a>
│       │   How Article IV Turns the States into a Federal Network
│       ├── <a href="https://web.zhovten.games/en/research/adjudicate-america-how-article-iii-turns-a-conflict-into-an-enforceable-judgment">III · Adjudicate America</a>
│       │   How Article III Turns a Conflict into an Enforceable Judgment
│       ├── <a href="https://web.zhovten.games/en/research/execute-america-how-article-ii-turns-a-decision-into-action">II · Execute America</a>
│       │   How Article II Turns a Decision into Action
│       └── <a href="https://web.zhovten.games/en/research/write-america-how-article-i-turns-intent-into-general-law">I · Write America</a>
│           How Article I Turns Intent into General Law
│
└── Related publishing infrastructure
    └── <a href="#artifact-zg-journal-template">ZG Journal Template</a>
</pre>

<p>The public site essays above are co-authored by Sam Starling and Oksana Dubinetska. The dates shown for these essays identify their published site revisions; they do not establish the dates of first publication. Translations are treated as projections of the same work. Software releases retain their institutional provenance in the linked source records.</p>

</details>

<details>
<summary><strong>Chronological register · confirmed public posts</strong></summary>

<br>

<!-- BEGIN GENERATED: PUBLICATION CHRONICLE -->
- 2026-12-13 — FANDOM.COM DOMAIN REGISTERED — meme — [Telegram](https://t.me/systems_thinking_log/15)
- 2026-12-11 — The Fragmented World of Literate Programming — [Telegram](https://t.me/systems_thinking_log/12)
- 2026-12-11 — A Map of Literate Programming — [Telegram](https://t.me/systems_thinking_log/13)
- 2026-12-10 — Software Archaeology — CWEB 3.0 and 3.1 — [LinkedIn](https://www.linkedin.com/posts/pan-canon_cweb-30-august-1993-sources-found-in-ctans-activity-7536843597804113920-raKn) · [Facebook](https://www.facebook.com/share/p/19qn47gWe6/)
- 2026-12-10 — Preliterate Programming — New Year’s gift — [LinkedIn](https://www.linkedin.com/posts/pan-canon_preliterate-programming-activity-7536888236833579008-oEqP) · [Facebook](https://www.facebook.com/share/p/1c8xLbwhpx/)
- 2026-12-10 — The Journey of a Single Click — 01. Who Else Hears Our Signal? — [Telegram](https://t.me/systems_thinking_log/10)
- 2026-12-08 — Cold Outreach Automation — Personalization — [LinkedIn](https://lnkd.in/p/dvfNbGXJ)
- 2026-12-08 — Clean Architecture — 01. What Are Design and Architecture? — [Telegram](https://t.me/systems_thinking_log/7)
- 2026-12-06 — Martians and Earth Robots — comic — [Telegram](https://t.me/systems_thinking_log/5)
- 2026-12-02 — The Journey of a Single Click — 00. Why Someone Needed Our Click — [Telegram](https://t.me/systems_thinking_log/2)
- 2026-11-22 — IRONCREED Request Log — personal commentary — [LinkedIn](https://www.linkedin.com/feed/update/urn:li:activity:7530078367753211904/)
- 2026-11-22 — Literate Programming — methodological continuation: SPIDER and HMAP — [LinkedIn](https://lnkd.in/p/eVb4_Ygu)
- 2026-11-01 — InterDead closed beta announcement — [Facebook](https://www.facebook.com/share/p/1KMLpkgS5q/)
- 2026-09-29 — Building a publishing pipeline for PDF articles — [Facebook](https://www.facebook.com/share/p/14uVeDMHnVH/)
- 2026-09-29 — Ada’s Machine Requiem — personal commentary — [Facebook](https://www.facebook.com/share/p/1SRyAPm26W/)
- 2026-09-29 — Literate Programming — personal research note — [Facebook](https://www.facebook.com/share/p/1F8DWeHx8s/)
- 2026-09-28 — InterDead website — personal commentary — [Facebook](https://www.facebook.com/share/p/19PsVBxrFe/)
<!-- END GENERATED: PUBLICATION CHRONICLE -->

</details>
