# ARIA Analyst Copilot
## Project concept and build intent

## 1. What this project is

This project is a portfolio-grade AI data product designed to demonstrate strong judgment across data engineering, business intelligence, AI engineering, retrieval design, cloud deployment, Dockerization, and practical software engineering workflow.

The core idea is to build an analyst copilot over real external data. A user should be able to ask natural language questions about the data and get grounded, useful, analyst-style answers.

This is not meant to be a generic chatbot. It is meant to feel like a well-engineered analytics system with clear boundaries, reliable execution, and thoughtful design choices.

The project should make it obvious that the builder understands:
- how to ingest and organize real data
- how to model data for analytics
- how to expose that data safely to an LLM
- how to combine structured data querying with document retrieval
- how to package and deploy the system cleanly
- how to work in a disciplined engineering style

The domain is intentionally flexible. The project is not tied to Bangladesh or any one topic. The topic should be chosen based on what data is actually available, stable, refreshable, and useful for demonstrating the full system.

---

## 2. What this project is trying to prove

This project exists to showcase the following capabilities in one coherent system.

### A. Data engineering capability
The project should show that raw external data can be collected from multiple public or open-access sources, scheduled, cleaned, standardized, and organized into analytics-ready tables.

It should visibly demonstrate:
- ingestion from real external data sources
- scheduled jobs and recurring refresh logic
- layered data organization
- clean transformation thinking
- data quality awareness
- sensible modeling choices

### B. BI and warehouse thinking
The project should show that the builder understands how to convert messy source data into something decision makers can analyze.

It should visibly demonstrate:
- clear dimensions and fact-like tables
- curated analytical views
- metrics that are actually useful
- dashboards that tell a story
- good naming, structure, and semantic consistency

### C. AI engineering capability
The project should show that the builder is not just calling an LLM blindly.

It should visibly demonstrate:
- constrained semantic parsing
- safe query generation
- reliable execution paths
- document retrieval without relying on a vector database
- answer synthesis grounded in retrieved evidence or query output
- routing logic between structured analytics and document understanding

### D. Fine-tuning awareness
The project should show that the builder knows where fine-tuning is actually valuable.

The fine-tuning component is not there for hype. It is there to demonstrate judgment.

The best place to fine-tune is the semantic parsing layer that turns user questions into structured intent, not the final answer writer. This shows that the builder understands where deterministic structure matters most.

### E. Dev workflow maturity
The project should also showcase engineering habits that make the work feel production-minded and team-friendly:
- Dockerization
- clean repo structure
- branch-based workflow
- pull request style thinking
- CI-friendly structure
- documentation discipline
- modular design
- evaluation mindset

---

## 3. What this project is not

This project is not trying to be:
- a general purpose LLM app
- a giant data platform
- a research-heavy experimental system
- a full production enterprise stack
- a fancy UI-first demo with weak internals
- a complex agent system with too many moving parts
- an overengineered architecture made just to look impressive

This project should remain focused, sharp, and realistic.

The goal is a strong MVP that is:
- showcaseable
- robust
- understandable
- well-scoped
- finishable in a short time
- easy to explain in an interview or portfolio walkthrough

---

## 4. Project context and motivation

The system is inspired by the broader ARIA idea of an AI analyst that can understand user questions, translate them into reliable database actions, retrieve relevant reference information when needed, and respond like an analyst rather than like a generic assistant.

The specific goal here is to create a flexible version of that concept around whichever domain has the best available data for the project timeline.

This is important. The project should not force a domain first and then struggle to find data. It should pick the domain based on data quality and project fit.

The topic should be chosen so that the project can clearly demonstrate:
- recurring ingestion
- useful transformations
- analytical modeling
- dashboards
- safe natural language analytics
- document retrieval over related reference material
- a clear demo story

This project is intentionally designed as a portfolio centerpiece rather than a throwaway prototype.

---

## 5. Topic selection principle

The project topic must remain topic-agnostic at the concept level. The actual domain should be selected later based on data availability.

The chosen topic should ideally have the following properties:
- data can be ingested daily, near real time, or on a frequent schedule
- data comes from one or more external sources
- the source format is reasonably accessible
- the data has enough structure to support analytics
- there is enough documentation, metadata, or reference material to support a document retrieval lane
- the topic produces meaningful questions that an analyst copilot can answer
- the topic is not too complex for the available build time
- the topic allows a clear warehouse and BI story

Examples of acceptable topic categories include:
- market and pricing intelligence
- weather and environmental intelligence
- mobility and transit analytics
- public health or epidemiology monitoring
- e-commerce and retail analytics
- energy usage and grid monitoring
- social media trend analysis if the source and legality are reasonable
- logistics and supply chain tracking
- sports analytics
- financial market or macro indicator monitoring
- public service performance analytics
- product, review, or marketplace intelligence

The final topic should be chosen pragmatically, not emotionally.

---

## 6. How the topic should be chosen

When selecting a topic, prioritize the following in order:

### 1. Data availability
There must be a real source that can be ingested without excessive scraping pain or legal ambiguity.

### 2. Refreshability
The data should update on a schedule that lets the project demonstrate ingestion cadence and freshness handling.

### 3. Analytical richness
The data should support trend, ranking, comparison, aggregation, anomaly, or filtering questions.

### 4. Documentation availability
There should be documents, metadata, source descriptions, methodology notes, or field definitions that can support the retrieval lane.

### 5. Simplicity of MVP
The topic should allow a focused MVP in a short time.

### 6. Demo value
The topic should be easy to explain and easy to showcase.

If a topic has exciting subject matter but poor data, it should be rejected.
If a topic has boring subject matter but excellent data and strong demo value, it should be considered strongly.

---

## 7. Core product idea

The product should behave like an AI analyst with two distinct retrieval and execution lanes.

### Lane 1: Structured data analytics
This lane handles questions that should be answered from tables and metrics.

Example intent:
- ranking
- comparisons
- trends
- aggregations
- filtered summaries
- metric-based questions
- anomaly-style questions
- top or bottom entity questions

The system should interpret the user question, convert it into a structured internal representation, safely construct a query, execute it, and summarize the results.

This lane is about reliability and analytical correctness.

### Lane 2: Document and reference retrieval
This lane handles questions that should be answered from documents, not from rows in a table.

Example intent:
- metric definitions
- methodology explanation
- source meaning
- field descriptions
- business interpretation guidance
- assumptions and caveats
- explanation of logic or thresholds

This lane should use a vectorless RAG style design based on PageIndex or a similar page-aware reasoning-oriented retrieval method.

This is important because it shows a deliberate retrieval choice rather than defaulting to embeddings and vector databases for everything.

### Hybrid behavior
Some questions require both lanes.

Example:
- "Why is this entity flagged as high risk?"
The structured path may provide the actual numbers and ranking.
The document path may provide the methodology behind the score or classification.

This hybrid ability is part of what makes the system feel mature.

---

## 8. Why vectorless RAG is part of this project

The use of PageIndex or a vectorless RAG style system is intentional.

This project should communicate the following idea:

Not every retrieval problem should default to vector search.

For long, structured, reference-like content, a vectorless, page-aware, structure-aware retrieval strategy can be a better conceptual fit.

Using PageIndex serves several purposes:
- shows awareness of alternative retrieval paradigms
- makes the project stand out from generic chat-with-documents demos
- provides a clear reason for why retrieval is being done this way
- supports grounded answers over documentation, methodology notes, and source descriptions
- helps demonstrate that the builder is choosing tools based on fit, not trend

However, PageIndex should not be used where it does not belong.

The structured data path should not be replaced with document retrieval. Warehouse questions should go through a controlled semantic parsing and query execution path.

This distinction is important to the identity of the project.

---

## 9. Why fine-tuning is part of this project

Fine-tuning is included to show practical AI engineering judgment, not to make the project look more advanced than it is.

The project should make it clear that:
- fine-tuning is being used selectively
- the target of fine-tuning is a narrow, valuable problem
- the fine-tuned component improves structured parsing or routing
- the use case is measured and controlled

The fine-tuning should conceptually focus on:
- mapping natural language analytics questions into structured intent
- improving the consistency of route selection
- improving extraction of metrics, filters, dimensions, and date ranges
- reducing failure cases and ambiguity in the semantic parsing step

This shows the builder understands that the most valuable improvement is often not making the final answer more eloquent, but making the interpretation layer more reliable.

The project should present fine-tuning as:
- a scoped enhancement
- a measurable improvement
- one part of a broader robust system
- not the centerpiece of the whole application

---

## 10. Why Docker, Git workflow, and engineering hygiene matter here

This project is not only about analytics and AI. It is also a signal of engineering maturity.

The repo and workflow should imply that the builder understands how real projects are organized.

The Docker story should show:
- reproducibility
- clean local setup
- isolated services and jobs
- a path toward deployment
- separation of concerns

The Git story should show:
- work broken into sensible features
- short-lived branches
- clear commit discipline
- ability to simulate a collaborative workflow
- evidence of planning and incremental delivery

This should not feel fake or theatrical.
It should feel like a solo builder working in a disciplined, team-compatible way.

The goal is not to pretend a big team exists.
The goal is to show that the codebase is being treated as if it could be handed to a team.

---

## 11. Success criteria for the MVP

A successful MVP should allow a reviewer, hiring manager, or technical peer to quickly understand that this is a serious portfolio project.

At the concept level, success means the system clearly demonstrates:

### Product-level success
- it solves a coherent problem
- it has a clear user story
- it is easy to explain in one sentence
- it feels useful rather than gimmicky

### Data-level success
- the data sources are real
- ingestion and refresh logic are visible
- the warehouse feels intentionally designed
- dashboards tell a meaningful story

### AI-level success
- the LLM is used with guardrails
- retrieval is intentionally split by data type
- the structured path feels safe and deterministic
- document retrieval feels grounded and explainable
- the answer feels like analyst output, not generic chat output

### Engineering-level success
- project structure is clean
- Docker and deployment are sensible
- repo discipline is visible
- the codebase can be reasoned about
- the system looks finishable and extensible

### Portfolio-level success
- the project is easy to demo in 3 to 5 minutes
- the design choices are easy to justify
- the project supports deep discussion if someone asks technical follow-ups
- the repo tells a coherent story

---

## 12. Constraints and practical reality

This project must respect real constraints.

### Time constraint
There is approximately 1.5 months available.
Work capacity is around 2 hours per day, 5 to 6 days per week.
This means the project has roughly 60 to 70 focused hours available.

Because of that:
- the MVP must remain narrow
- the design should be smart, not large
- reuse of strong libraries is expected
- infrastructure should be simple
- the system should prioritize depth over breadth

### Budget constraint
The project can spend around 50 USD if needed.
This means:
- small paid cloud usage is acceptable
- short GPU rentals for fine-tuning are acceptable
- always-on expensive services are not appropriate
- cost should still remain thoughtful

### Complexity constraint
The project should not become an enterprise simulation.
It should be robust and thoughtful, but not bloated.

This means:
- fewer services, better integration
- strong abstractions, not too many abstractions
- deliberate scope boundaries
- clear non-goals

---

## 13. Design philosophy

Codex should understand the following design philosophy and preserve it in all implementation decisions.

### Principle 1: Deterministic where possible
The system should use the LLM where semantic interpretation helps, but deterministic logic where correctness matters.

### Principle 2: Separate structured analytics from document understanding
Do not blur the line between table queries and document retrieval.
That separation is a core strength of the project.

### Principle 3: Prefer robust MVP choices over ambitious fragile choices
Choose what can be completed well, not what sounds most impressive.

### Principle 4: Good architecture should reduce complexity, not create it
Abstractions should make the project cleaner and easier to reason about.

### Principle 5: The project should be explainable end to end
A reviewer should be able to understand the full system flow with minimal effort.

### Principle 6: Retrieval choice should be justified by data type
Use vectorless document retrieval where document structure matters.
Use safe semantic-to-query translation where structured data matters.

### Principle 7: Fine-tuning should be scoped and justified
Fine-tuning is not for show. It should solve a clear narrow problem.

### Principle 8: Portfolio readability matters
The repo should be easy to navigate.
Documentation should help a reviewer understand intent quickly.

### Principle 9: Topic follows data
The project topic should be chosen based on the best available data, not based on attachment to a domain idea.

### Principle 10: Demo value matters
Whenever there are two similar options, prefer the one that is easier to demonstrate clearly and convincingly.

---

## 14. What the final system should feel like

The final experience should feel like this:

A user opens the app and asks a question in normal language.

The system understands whether the question is:
- a structured analytics question
- a document or reference question
- or a hybrid question

If it is structured, the system interprets the intent safely and runs a controlled query.
If it is document-based, it uses the page-aware vectorless retrieval approach.
If it is hybrid, it combines both.

Then it produces a concise, useful, grounded answer in an analyst tone.

The user should feel that the system:
- understands data questions
- respects analytical structure
- knows its sources
- can explain itself
- does not hallucinate wildly
- behaves more like an analyst assistant than like a generic chatbot

This experience should remain the same regardless of topic.

---

## 15. Recommended demonstration story

The project should be demoable through a simple story.

### Demo narrative
1. Show that real external data is being ingested and refreshed.
2. Show that the data is organized into analytics-ready form.
3. Show one or two dashboards to prove warehouse and BI thinking.
4. Ask a structured natural language question and show it being answered from the warehouse.
5. Ask a methodology or metric-definition question and show the document retrieval path.
6. Ask a hybrid question that uses both.
7. Mention that the semantic parser was improved through targeted fine-tuning.
8. Mention that the entire system is containerized and built with disciplined repo practices.

This makes the project feel coherent and layered.

---

## 16. Recommended scope boundaries

To keep this project realistic, the MVP should remain inside the following boundaries.

### In scope
- a few real data sources
- scheduled ingestion
- cleaned and transformed analytical tables
- a limited but meaningful metric set
- a small number of strong dashboards
- safe natural-language-to-analytics flow
- vectorless document retrieval for references and methodology
- a limited fine-tuning step for the parser or routing layer
- containerization
- disciplined repo structure and branch-based workflow
- a clean demo experience

### Out of scope for MVP
- a giant multi-tenant platform
- real-time streaming complexity unless absolutely necessary
- large-scale agent orchestration
- many model providers
- large document management systems
- overly advanced auth and roles
- enterprise observability stacks
- complex front-end polish beyond what is needed for a good demo
- multiple cloud providers
- heavy infrastructure-as-code unless it adds clear value

The main goal is a convincing, complete MVP.

---

## 17. How Codex should think about topic choice

Codex should treat topic choice as a practical project decision, not a fixed assumption.

If the originally imagined topic does not have good data, Codex should help choose a better one.

Codex should prefer topics where:
- the data is easy enough to access
- the data changes often enough to justify scheduling
- the analytical questions are intuitive
- the dashboards can tell a clear story
- the topic has supporting documents or metadata for retrieval
- the MVP can be completed within the time budget

Codex should not force the project into a weak topic just because it was mentioned earlier in conversation.

A strong topic is one that lets the system architecture shine.
A weak topic is one that makes every part of the project harder for no good reason.

---

## 18. What kinds of data fit the project best

The best-fit data types are those that naturally support both analytics and explanation.

Examples include:
- time series with entity dimensions
- event or transaction style records
- periodically updated listings
- operational metrics
- public indicators
- status feeds
- market or inventory data
- mobility or movement data
- weather or environmental feeds
- review and product metadata
- sports match and player statistics
- logistics and shipment tracking
- financial or trading indicators
- public service or civic metrics

The best source ecosystems are those that provide:
- machine-readable data or reasonably parsable web data
- stable identifiers
- timestamps
- structured fields
- metadata or documentation
- recurring updates

---

## 19. Expected system identity

This project should be recognizable as:

A cloud-deployable AI analyst system that combines warehouse analytics, vectorless document retrieval, targeted fine-tuning, and disciplined engineering practices over a domain selected pragmatically based on high-quality data availability.

That sentence should remain true throughout implementation.

---

## 20. Tone and quality bar

The quality bar is:
- practical
- logical
- thoughtful
- clean
- robust
- not flashy for the sake of flash
- not academic for the sake of academic complexity
- not overbuilt
- not sloppy

The system should look like it was built by someone who understands both product intent and engineering tradeoffs.

It should give the impression:
"This person makes smart decisions."

---

## 21. What should make this project stand out

The project should stand out because of the combination of choices, not because of any one technology.

The differentiators are:
- real external data chosen intelligently
- visible ETL and warehouse thinking
- BI layer that supports the AI layer
- structured safe natural-language-to-query design
- vectorless PageIndex-style document retrieval
- targeted fine-tuning in the right place
- Dockerized setup
- disciplined repo workflow
- clear product narrative

Many projects show one or two of these.
This project should show them working together coherently.

---

## 22. Definition of a strong final result

A strong final result is one where someone reviewing the project can say:

- this is not a toy chatbot
- this person understands data systems
- this person understands when and how to use LLMs responsibly
- this person can structure a project well
- this person can make good tradeoff decisions
- this person can build something complete and demoable under constraints

That is the standard this project is aiming for.

---

## 23. Final instruction to Codex

When helping with this repository, always optimize for the following:

1. Preserve the core concept.
2. Keep the MVP tight and finishable.
3. Make the structured analytics path reliable.
4. Make the document retrieval path deliberate and clearly separate.
5. Use fine-tuning only where it has clear value.
6. Keep the repo clean and team-friendly.
7. Favor strong engineering judgment over unnecessary complexity.
8. Choose the topic based on the best available data.
9. Build something that is easy to demo, easy to explain, and impressive because it is coherent.

This project is not trying to be the biggest possible system.

It is trying to be a sharp, credible, well-engineered AI analytics product that demonstrates excellent taste and practical technical maturity, regardless of the final domain selected.