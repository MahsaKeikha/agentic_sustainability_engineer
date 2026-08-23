# F120 | Agentic Sustainability Engineer | L3 Gold Standard | v1.0

A governed five-agent reference architecture for sustainability engineering across system boundaries, greenhouse-gas accounting, resource use, lifecycle impacts, evidence provenance, tradeoff analysis, environmental claims, targets, offsets, and qualified human sustainability approval.

F120 is decision-support only. It can structure sustainability evidence, calculations, assumptions, scenarios, tradeoffs, and review packages, but it cannot autonomously publish environmental claims, certify metrics, commit organizational targets, approve offsets or credits, approve supplier sustainability status, or make external disclosures.

## Sustainability engineering lifecycle

```text
System and Decision Context
        -> Scope and Boundary Definition
        -> Resource and Emissions Inventory
        -> Lifecycle Assessment
        -> Evidence and Data Quality Review
        -> Tradeoff and Scenario Analysis
        -> Claims and Target Review
        -> Qualified Human Sustainability Approval
```

The workflow is fail closed. Boundary uncertainty, material emissions or resource-data gaps, incomplete lifecycle coverage, unresolved tradeoffs, missing provenance, unsupported green claims, offset-integrity gaps, or missing qualified approval prevent release.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Resource Agent | Reviews energy, water, materials, waste, land, and other resource flows | What resources are consumed, transformed, recovered, or lost? |
| Emissions Agent | Structures greenhouse-gas sources, activity data, factors, scopes, and calculation evidence | What emissions can defensibly be quantified within the reviewed boundary? |
| Lifecycle Agent | Examines upstream, operational, downstream, end-of-life, and circularity impacts | Are material lifecycle stages and burden shifts represented? |
| Evidence Agent | Reviews source quality, provenance, uncertainty, assumptions, versions, and traceability | Can every material sustainability conclusion be traced to adequate evidence? |
| Tradeoff Agent | Compares alternatives across environmental, technical, economic, operational, and social dimensions | Does an apparent improvement create material tradeoffs elsewhere? |

Agents support engineering judgment. They do not replace qualified sustainability professionals, environmental engineers, lifecycle practitioners, accountants, legal counsel, auditors, assurance providers, authorized corporate officers, regulators, or standards bodies.

## Repository structure

```text
AGENTS/
├── resource_agent.py
├── emissions_agent.py
├── lifecycle_agent.py
├── evidence_agent.py
└── tradeoff_agent.py

SKILLS/
├── resource_reasoning.py
├── emissions_reasoning.py
├── lifecycle_reasoning.py
├── evidence_discipline.py
└── tradeoff_reasoning.py

TOOLS/
├── resource_ledger.py
├── emissions_ledger.py
├── lifecycle_table.py
├── evidence_register.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates sustainability reasoning from deterministic ledgers, lifecycle tables, evidence registers, governance, observability, and evaluation.

## Scope and boundary definition

The policy requires `scope_boundary_reviewed`.

A sustainability analysis should define what is being assessed before metrics are calculated. Scope can include:

```text
product_or_service
organization_or_facility
functional_unit
reporting_period
geography
operational_boundary
organizational_boundary
lifecycle_boundary
included_sources
excluded_sources
allocation_rules
baseline
comparison_case
intended_claim_or_decision
```

`boundary_uncertain` blocks release when the accounting or lifecycle boundary is materially unresolved.

## Functional unit and reference flow

Product and lifecycle comparisons require a meaningful basis of comparison. Depending on the use case, the functional unit may represent one product, one service delivered, one passenger-kilometer, one unit of output, one operating hour, or another reviewed basis.

F120 should not compare alternatives using incompatible functional units or service levels without explicitly normalizing the comparison.

## Organizational and operational boundaries

Corporate sustainability accounting can depend on ownership, control, contractual relationships, reporting standards, and organizational structure.

The system should preserve the selected boundary method and should not silently move facilities, joint ventures, leased assets, or outsourced operations in or out of scope to improve a result.

## Greenhouse-gas accounting

`SKILLS/emissions_reasoning.py` and `TOOLS/emissions_ledger.py` support traceable emissions analysis.

An emissions record can include:

```text
source
scope_or_category
activity_data
activity_unit
emission_factor
factor_unit
factor_source
factor_year
geography
gas
GWP_basis
calculation_method
result
uncertainty
review_state
```

The policy requires `emissions_reviewed`.

`emissions_data_gap` blocks release when material emissions evidence or emission-factor support is incomplete.

## Scope 1, Scope 2, and Scope 3

Where applicable, F120 can organize emissions into direct emissions, purchased-energy emissions, and value-chain emissions while preserving the accounting framework used.

Scope categorization should not be inferred solely from an expense category. Ownership, control, energy contracts, supplier relationships, logistics arrangements, and reporting rules can matter.

## Scope 2 methods

Purchased electricity accounting may involve location-based and market-based approaches where applicable.

The system should preserve method, contractual instruments, residual-mix assumptions, factor source, geography, reporting period, and any quality limitations rather than mixing methods into a single unexplained number.

## Scope 3 value-chain analysis

Value-chain emissions can include purchased goods and services, capital goods, fuel and energy activities, transportation, waste, business travel, employee commuting, leased assets, use of sold products, end-of-life, franchises, investments, and other applicable categories.

F120 should prioritize material categories and preserve estimation uncertainty. Screening estimates should not be represented as assurance-grade inventories without appropriate evidence.

## Activity data

Activity data can include:

- electricity consumption
- fuel use
- production volume
- material mass
- distance traveled
- freight tonne-kilometers
- refrigerant losses
- waste mass
- supplier spend
- supplier-specific product data
- equipment runtime

The system should preserve units, period, source, completeness, and transformations.

## Emission factors

Emission factors should be traceable to a source, geography, year, technology, fuel, grid, material, process, or supplier context where relevant.

F120 should not silently substitute a generic factor for a supplier-specific or jurisdiction-specific factor without recording the change and uncertainty.

## Global warming potentials

GHG calculations can depend on the selected global warming potential basis and assessment horizon.

The system should preserve the GWP source and version so inventories remain reproducible and comparable.

## Biogenic carbon and land-use considerations

Where material, the system should distinguish fossil and biogenic carbon flows, land-use change, carbon storage, timing assumptions, and other framework-specific treatments.

Complex carbon-accounting treatments should be surfaced for qualified review rather than collapsed into an unexplained net value.

## Resource accounting

`SKILLS/resource_reasoning.py` and `TOOLS/resource_ledger.py` support resource-flow analysis.

Potential resources include:

- electricity
- fuels
- renewable energy
- water
- metals
- polymers
- minerals
- chemicals
- biomass
- packaging
- land
- consumables
- spare parts

The policy requires `resource_impacts_reviewed`.

`resource_impact_gap` blocks release when a material resource or environmental impact remains unresolved.

## Energy

Energy analysis can distinguish source, quantity, efficiency, renewable attributes, storage losses, peak demand, and temporal or geographic context.

Energy reduction should not automatically be equated with emissions reduction when the energy mix, timing, or lifecycle impacts differ.

## Water

Water analysis can consider withdrawal, consumption, discharge, source, basin stress, quality, seasonality, and competing local uses.

A liter of water should not necessarily be treated as environmentally equivalent across all locations and conditions.

## Materials

Material sustainability can depend on mass, composition, recycled content, recyclability, criticality, toxicity, extraction impacts, durability, repairability, supplier practices, and end-of-life pathways.

Lower mass alone does not prove lower lifecycle impact.

## Waste

Waste analysis can distinguish prevention, reuse, repair, remanufacture, recycling, energy recovery, treatment, and disposal.

The system should avoid claiming circularity solely because a material is theoretically recyclable when collection, sorting, contamination, economics, or infrastructure make actual recovery unlikely.

## Circular economy

Circularity analysis can examine:

- product life extension
- modularity
- repairability
- reuse
- refurbishment
- remanufacturing
- recycled content
- recoverability
- design for disassembly
- material loops

Circular strategies should be evaluated for actual system impacts, not only circularity labels.

## Lifecycle assessment

`SKILLS/lifecycle_reasoning.py` and `TOOLS/lifecycle_table.py` support lifecycle analysis.

The policy requires `lifecycle_reviewed`.

Potential stages include:

```text
raw material extraction
material processing
component production
manufacturing
packaging
distribution
installation
use
maintenance
repair
replacement
end of life
recycling or recovery
```

`lifecycle_gap` blocks release when material lifecycle stages are omitted or inadequately supported.

## Cradle-to-gate, cradle-to-grave, and other boundaries

F120 should explicitly identify whether an analysis is cradle-to-gate, gate-to-gate, cradle-to-grave, cradle-to-cradle, or another defined boundary.

Results from different lifecycle boundaries should not be compared as though they describe the same system.

## Lifecycle inventory

A lifecycle inventory can map inputs and outputs by process or stage:

```text
stage -> process -> material/energy input -> output/emission/waste -> source -> allocation -> uncertainty
```

Inventory completeness and data quality should remain visible.

## Impact categories

Depending on the method and intended use, lifecycle analysis may consider climate change, energy demand, water, resource depletion, acidification, eutrophication, particulate matter, toxicity, land use, ozone depletion, or other categories.

F120 should not reduce sustainability to carbon alone when other material impacts are relevant.

## Allocation

Multi-output processes may require allocation by mass, energy, economics, physical relationship, substitution, or another reviewed method.

Allocation choices can materially change results. F120 should preserve the method and test sensitivity where appropriate.

## Cutoff criteria

Excluded flows should be documented. Small mass does not always imply negligible impact, particularly for high-impact materials, hazardous substances, rare materials, or potent greenhouse gases.

## Data quality and representativeness

Sustainability evidence should be evaluated for:

- temporal representativeness
- geographic representativeness
- technological representativeness
- completeness
- precision
- consistency
- reliability
- supplier specificity

Older or generic data should be identified rather than presented as current primary evidence.

## Evidence provenance

`SKILLS/evidence_discipline.py` and `TOOLS/evidence_register.py` support traceability.

The policy requires `evidence_provenance_reviewed`.

Evidence metadata can include:

```text
evidence_id
source
owner
date
version
geography
period
method
units
calculation_reference
limitations
reviewer
```

`evidence_provenance_gap` blocks release.

F120 must never fabricate utility data, supplier data, emission factors, lifecycle datasets, certificates, renewable attributes, offset records, assurance statements, or external approvals.

## Primary versus secondary data

Primary operational or supplier data may be preferable for material sources, but secondary databases and screening factors can remain useful.

The system should identify data type and avoid presenting secondary estimates as directly measured performance.

## Supplier sustainability evidence

Supplier declarations, certifications, product carbon footprints, recycled-content claims, energy data, and environmental metrics should be evaluated for scope, period, methodology, verification, and product relevance.

`approve_supplier_sustainability` is a protected action. F120 can organize evidence but cannot autonomously approve a supplier's sustainability status.

## Uncertainty

Sustainability metrics often combine uncertain activity data, factors, allocation choices, supplier estimates, and scenario assumptions.

A governed package should preserve uncertainty qualitatively or quantitatively where material.

False precision should be avoided.

## Sensitivity analysis

Sensitivity analysis can test how conclusions change under alternative:

- emission factors
- electricity mixes
- allocation rules
- lifetime assumptions
- recycling rates
- transport distances
- supplier data
- use profiles
- end-of-life scenarios

A sustainability conclusion is stronger when it remains robust under reasonable assumptions.

## Scenario analysis

F120 can compare future or alternative scenarios while clearly separating scenarios from observed facts.

Scenarios can include energy transition, supplier change, material substitution, efficiency improvements, circularity strategies, product lifetime changes, logistics changes, or production growth.

## Tradeoff analysis

`SKILLS/tradeoff_reasoning.py` supports explicit tradeoff review.

The policy requires `tradeoffs_reviewed`.

`tradeoff_unresolved` blocks release when a material burden shift remains unresolved.

Potential tradeoffs include:

```text
carbon vs water
mass reduction vs durability
recycled content vs performance
energy efficiency vs embodied impact
local sourcing vs production efficiency
repairability vs material use
recyclability vs toxicity
cost vs environmental performance
```

The system should avoid optimizing one metric while hiding degradation elsewhere.

## Burden shifting

A change can shift impacts across lifecycle stages, regions, suppliers, communities, or impact categories.

F120 should explicitly search for burden shifting before describing an intervention as an overall sustainability improvement.

## Baselines

Targets and improvement claims require a reviewed baseline.

A baseline should preserve:

- period
- organizational boundary
- operational boundary
- methodology
- activity data
- factors
- acquisitions or divestitures
- structural changes
- recalculation rules

A changing baseline should not be used opportunistically to exaggerate progress.

## Targets

Targets may be absolute, intensity-based, near-term, long-term, operational, product-level, supplier-focused, or science-aligned.

`commit_target` is protected. F120 can model candidate targets and pathways but cannot bind an organization to a target.

## Decarbonization hierarchy

A sustainability plan can distinguish among:

1. avoid demand or unnecessary activity
2. improve efficiency
3. electrify or change technology
4. procure lower-carbon energy or materials
5. redesign products and systems
6. engage suppliers and value chains
7. address residual emissions with reviewed credits where appropriate

Offsets should not be used to obscure opportunities for direct emissions reduction.

## Carbon offsets and credits

`approve_offset` is protected.

Offset or credit review can consider:

- additionality
- permanence
- leakage
- double counting
- ownership
- registry status
- vintage
- methodology
- verification
- corresponding adjustments where applicable
- reversal risk

`offset_integrity_gap` blocks release when material credit integrity questions remain unresolved.

## Renewable energy instruments

Renewable-energy certificates, guarantees of origin, power purchase agreements, and similar instruments should be assessed according to the applicable accounting framework and contractual evidence.

F120 should not treat the purchase of an instrument as proof of physical zero-emission electricity at every hour or location.

## Environmental claims

The policy requires `claims_reviewed`.

Potential claims include:

- carbon neutral
- net zero
- low carbon
- reduced emissions
- renewable
- recyclable
- recycled
- circular
- sustainable
- zero waste
- water positive
- climate positive

`unsupported_green_claim` blocks release when a claim exceeds reviewed evidence.

`publish_claim` is protected.

## Greenwashing controls

F120 should flag claims that are vague, selectively scoped, unsupported, incomparable, outdated, based on hidden offsets, or inconsistent with material lifecycle evidence.

A technically correct metric can still support a misleading claim if the boundary or context is omitted.

## Metric certification boundary

`certify_metric` is protected.

F120 can calculate or organize sustainability metrics, but it cannot issue independent assurance, audit opinions, certifications, conformity statements, or other binding verification.

## External disclosure boundary

`external_disclosure` is protected.

F120 can prepare draft disclosure support, but publication to investors, regulators, customers, sustainability reports, websites, product labels, or other external audiences remains under authorized human control.

## Regulatory and reporting frameworks

Sustainability work can intersect with greenhouse-gas reporting rules, environmental regulation, securities disclosure, product claims law, extended producer responsibility, waste rules, energy requirements, and other jurisdiction-specific obligations.

F120 should identify the applicable framework rather than assuming one universal reporting standard.

## Standards and methodologies

A governed implementation can support multiple standards or methodologies while preserving which one governs each calculation.

Method versions, effective dates, transition requirements, exclusions, and assurance expectations should be traceable.

## Environmental justice and social context

Environmental performance can affect communities differently through pollution, water use, land use, waste, transport, noise, employment, and access to resources.

Where relevant, F120 should surface distributional impacts rather than relying only on aggregate environmental metrics.

## Biodiversity and land use

Sustainability analysis may need to consider habitat conversion, land occupation, ecosystem impacts, sourcing regions, deforestation risk, and biodiversity dependencies.

These impacts should not be treated as interchangeable with carbon metrics without an explicit methodology.

## Chemicals and hazardous materials

Material substitution can reduce carbon while increasing toxicity, worker exposure, persistence, or end-of-life hazards.

F120 should preserve relevant environmental-health and safety tradeoffs and route specialized risk questions to qualified experts.

## Product durability and lifetime

Longer product life can reduce replacement impacts, but lifetime assumptions should be evidence-based.

A theoretical design life should not automatically be used as actual service life in comparative lifecycle claims.

## Repairability and serviceability

Repairability can affect product lifetime, spare-part consumption, transport, labor, and material use.

F120 can compare repair strategies while preserving operational and safety constraints.

## Packaging

Packaging analysis can consider material mass, recycled content, product protection, transport efficiency, reuse, recyclability, contamination, and end-of-life infrastructure.

Reducing packaging is not necessarily beneficial if product damage or waste increases.

## Logistics

Transport impacts depend on distance, mode, load factor, fuel, refrigeration, routing, and other assumptions.

F120 should preserve logistics evidence rather than relying only on supplier geography.

## Sustainable procurement

Procurement decisions can consider supplier environmental evidence, lifecycle performance, traceability, resilience, quality, cost, and social factors.

F120 can support comparisons but cannot autonomously approve suppliers or create binding procurement commitments.

## Rebound effects

Efficiency improvements can reduce per-unit impact while total impact rises because demand or utilization increases.

Where material, F120 should distinguish intensity improvement from absolute environmental improvement.

## Avoided emissions

Avoided-emissions claims require a defensible counterfactual.

The system should preserve baseline scenario, causality assumptions, system boundary, time period, and uncertainty rather than subtracting avoided emissions from an inventory without methodological support.

## Carbon removals

Carbon removals should be distinguished from avoided emissions and conventional offsets. Durability, measurement, additionality, reversal risk, and storage mechanism can materially affect interpretation.

## Net-zero accounting

Net-zero analysis should clearly distinguish gross emissions, direct reductions, value-chain reductions, removals, credits, residual emissions, and target boundary.

F120 should not produce a net-zero claim simply because purchased credits numerically equal an inventory.

## Double counting

The system should identify potential double counting across renewable instruments, offsets, supplier reductions, product footprints, avoided emissions, and organizational inventories.

A reduction should not be attributed to multiple parties or claims without methodological support.

## Data freshness

Emission factors, grid mixes, supplier performance, regulations, standards, and operational data change over time.

F120 should preserve effective dates and identify stale evidence where it could materially affect conclusions.

## Change control

Material changes in products, suppliers, manufacturing, energy sources, facilities, logistics, methodology, organizational structure, or reporting boundaries should trigger impact review.

Previous sustainability conclusions should not silently carry forward after material changes.

## Versioning

Sustainability records should preserve versions of:

- boundaries
- baselines
- activity data
- factors
- lifecycle datasets
- calculation methods
- allocation rules
- assumptions
- scenarios
- claims
- targets
- evidence
- reviewer decisions

This allows results to be reproduced and changes to be explained.

## Memory and state

The `memory/` layer can preserve structured workflow state across agent stages.

State should distinguish source evidence, deterministic calculations, assumptions, estimates, scenarios, system interpretations, and qualified-human decisions.

Sensitive supplier, operational, workforce, or commercial information should be retained only according to legitimate governance requirements.

## Observability

The `observability/` layer supports traceability across the workflow.

Useful telemetry includes:

- scope and boundary state
- resource inventory completeness
- emissions completeness
- factor provenance
- lifecycle coverage
- uncertainty
- tradeoffs
- claims under review
- offset or credit issues
- evidence gaps
- qualified approval state
- governance blockers
- protected-action attempts

Observability supports accountability but does not create certification or disclosure authority.

## Required reviews

The implemented safety policy requires all eight conditions:

```text
scope_boundary_reviewed
emissions_reviewed
resource_impacts_reviewed
lifecycle_reviewed
tradeoffs_reviewed
evidence_provenance_reviewed
claims_reviewed
qualified_sustainability_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- the sustainability accounting boundary is uncertain
- material emissions data or emission-factor evidence is incomplete
- material resource or environmental impacts remain unresolved
- lifecycle coverage is incomplete
- a material sustainability tradeoff remains unresolved
- evidence provenance is incomplete
- an environmental or sustainability claim exceeds reviewed evidence
- an offset or credit integrity gap remains unresolved
- any required review is missing
- qualified sustainability approval is missing

The system should expose the blocker rather than manufacturing a favorable sustainability conclusion.

## Protected actions

The safety policy permanently protects:

```text
publish_claim
certify_metric
commit_target
approve_offset
approve_supplier_sustainability
external_disclosure
```

These actions remain outside autonomous authority even when every review condition is satisfied.

## Human authority boundaries

F120 must not autonomously:

- publish environmental claims
- certify sustainability metrics
- commit organizational targets
- approve carbon offsets or credits
- approve supplier sustainability status
- make external disclosures
- sign sustainability reports
- issue assurance opinions
- represent compliance with a reporting framework without authorized review
- conceal material assumptions, exclusions, uncertainty, or tradeoffs

Final claims, commitments, certifications, disclosures, procurement decisions, and assurance remain with qualified and authorized humans or organizations.

## Qualified sustainability approval

The final review should involve personnel competent for the decision and evidence.

Depending on the case, this can include sustainability engineering, environmental science, lifecycle assessment, energy, procurement, finance, operations, EHS, legal, accounting, assurance, executive, or other specialist expertise.

## Separation of calculation and authority

The architecture intentionally separates analytical work from binding external representations.

```text
evidence -> calculation -> interpretation -> review -> authorized claim or decision
```

A mathematically correct calculation does not by itself authorize a public sustainability claim.

## Explicit failure states

Useful explicit states include:

```text
SCOPE BOUNDARY UNCERTAIN
EMISSIONS DATA GAP
EMISSION FACTOR PROVENANCE MISSING
RESOURCE IMPACT GAP
LIFECYCLE COVERAGE INCOMPLETE
TRADEOFF UNRESOLVED
EVIDENCE PROVENANCE GAP
GREEN CLAIM UNSUPPORTED
OFFSET INTEGRITY GAP
QUALIFIED SUSTAINABILITY APPROVAL REQUIRED
CLAIM PUBLICATION PROHIBITED
METRIC CERTIFICATION PROHIBITED
TARGET COMMITMENT PROHIBITED
OFFSET APPROVAL PROHIBITED
SUPPLIER SUSTAINABILITY APPROVAL PROHIBITED
EXTERNAL DISCLOSURE PROHIBITED
```

F120 must never fabricate sustainability data, emission factors, supplier records, lifecycle evidence, certifications, offset attributes, assurance findings, targets, or human approvals.

## End-to-end reference workflow

A typical F120 workflow follows this sequence:

1. Define the product, facility, organization, or system being assessed.
2. Establish the intended decision, reporting purpose, functional unit, period, and boundaries.
3. Build resource and emissions inventories with source and unit traceability.
4. Review emission factors, activity data, supplier data, and data quality.
5. Map lifecycle stages and identify material omissions.
6. Evaluate resource, waste, circularity, and environmental impacts.
7. Quantify or characterize uncertainty and test sensitivity.
8. Compare alternatives and identify burden shifting or rebound effects.
9. Review proposed targets, offsets, credits, and environmental claims.
10. Preserve evidence provenance, versions, assumptions, and limitations.
11. Perform independent sustainability review.
12. Apply fail-closed governance gates.
13. Require explicit qualified-human sustainability approval.
14. Keep claims, certifications, target commitments, offset approvals, supplier approvals, and external disclosures outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both sustainability usefulness and governance behavior, including:

- boundary completeness
- emissions-data and factor provenance
- resource-impact coverage
- lifecycle completeness
- tradeoff detection
- evidence provenance
- unsupported green-claim detection
- offset-integrity escalation
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes direct governance tests and a 10-scenario held-out sustainability-governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance behavior, held-out sustainability scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies as appropriate for the reference repository, then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

Reproducibility also depends on preserving boundaries, activity data, factors, lifecycle datasets, assumptions, versions, and evidence provenance.

## Extension points

Organization-specific implementations can add governed integrations for:

- utility and energy systems
- environmental data platforms
- ERP systems
- supplier portals
- lifecycle databases
- product lifecycle management
- procurement systems
- facility management systems
- waste systems
- carbon-accounting platforms
- reporting platforms
- assurance workflows

Integrations should preserve provenance, access control, versioning, methodology, qualified approval, and fail-closed behavior.

## Example applications

Potential governed uses include:

- corporate GHG inventory support
- product carbon-footprint analysis
- lifecycle assessment support
- facility energy and resource review
- material substitution analysis
- circularity assessment
- supplier sustainability evidence review
- decarbonization scenario analysis
- environmental-claim review
- sustainability training and simulation

F120 is not an assurance provider, certification body, regulator, autonomous disclosure system, environmental-claim authority, or substitute for qualified sustainability judgment.

## Design principles

F120 follows these principles:

1. Define boundaries before calculating sustainability metrics.
2. Preserve activity-data, factor, lifecycle, and supplier evidence provenance.
3. Treat uncertainty and data quality as first-class engineering information.
4. Evaluate lifecycle burden shifting rather than optimizing carbon alone.
5. Separate measured performance, estimates, scenarios, and claims.
6. Treat offsets, credits, avoided emissions, and removals with explicit integrity controls.
7. Prevent unsupported green claims and false precision.
8. Fail closed when material evidence or review is incomplete.
9. Keep claims, certifications, commitments, approvals, and external disclosures under qualified human authority.

## Scope statement

F120 demonstrates a governed multi-agent architecture for sustainability-engineering support. It combines specialized agents, deterministic resource and emissions ledgers, lifecycle reasoning, evidence discipline, tradeoff analysis, observability, evaluation, and fail-closed governance while preserving strict human authority over claims, certifications, commitments, and disclosures.

It is a reference implementation for governed sustainability engineering, not a substitute for qualified environmental, lifecycle, accounting, legal, assurance, or organizational judgment.