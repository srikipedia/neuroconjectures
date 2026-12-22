# Neuroconjectures

An open catalog of **falsifiable claims in neuroscience**. Each entry states a claim, what changes
if it holds, the published evidence that motivates it, the result that would prove it wrong, and a
concrete experiment that would settle it.

The model is Anthropic's [Claude Conjectures](https://conjectures.claude.com) — a public list of
candidate discoveries, each testable — applied to neuroscience and curated from the published
literature.

## What counts as an entry

A conjecture, not an open question. "How does the cortex assign credit?" is not an entry.
"Imposing a burst-rate change in apical dendrites during learning will shift synaptic weights in
the direction a burst-dependent rule predicts" is, because an experiment can come back the other
way.

Every entry carries two fields that do the real work:

- a **falsifier** — the specific observation that would retire it. If you cannot write one, the
  entry is not ready.
- **stakes** — what changes if the claim holds. Which method turns out to measure the wrong
  variable, which model class is validated or discarded, which therapeutic target moves. This is
  what a reader uses to decide whether an entry is worth a year of their life, so vagueness here
  ("would transform our understanding") fails review as surely as a missing falsifier.

## Addressing an entry

Every conjecture has its own URL: `srikipedia.github.io/neuroconjectures/#nc-0014` opens NC-0014 directly, so an
entry can be cited in a grant application, sent to a collaborator or bookmarked. Each entry's
detail view carries a copy-link button.

## Classification

Entries are tagged on seven facets at once, so the catalog can be read along any of them. An entry
may belong to several domains — most interesting ones do.

| Facet | Terms |
|---|---|
| Domain | molecular, cellular, systems, computational, NeuroAI |
| Brain region | 16 terms, from primary visual cortex to invertebrate CNS |
| Species | 10 terms, including cross-species and in silico |
| Scale of organisation | molecule → synapse → dendrite → neuron → microcircuit → area → network → organism |
| Modality | 16 terms, from patch clamp to EM connectomics to ANN training |
| Effort to test | under a year, one to three years, three years or more |
| Needs access to | 11 terms: live human tissue, non-human primates, transgenic lines, volume EM, large compute, a method that does not exist yet … |

The last two make the catalog answerable to the question a lab actually asks: *what could we start
on with what we already have?* Filtering to "under a year" leaves the entries that need only
existing or public data; filtering by access leaves the ones your facility can support.

The controlled vocabularies live in [`data/taxonomy.json`](data/taxonomy.json). Add a term by
proposing it in a pull request rather than inventing one inline; the validator rejects unknown tags.

## Status of this repository

**Seed set, drafted for expert review.** The 28 entries here were assembled to exercise the schema
and the site across all five domains. They are starting points, and some will be wrong, redundant
with work already published, or badly posed. None has been adjudicated.

Before any public release every entry needs a domain expert to confirm that it is not already
settled in the literature, that the falsifier is actually decisive, and that the proposed test is
feasible.

## On the citations

Each entry cites published work that motivates it. **Citing a paper does not mean its authors
stated or endorse the conjecture.** The claim is the catalog's; the citation is context.

Reference metadata in [`data/references.json`](data/references.json) — titles, journals, years,
DOIs — was retrieved programmatically from PubMed, not transcribed by hand, so entries cannot
drift onto papers that do not exist.

## Layout

```
index.html              the catalog site: cross-filtering on all five facets
data/conjectures.json   the entries
data/taxonomy.json      controlled vocabularies
data/references.json    verified PubMed metadata
schema/                 JSON Schema for an entry
scripts/validate.py     structural and vocabulary checks
```

## Running it

The page fetches its data, so serve the folder rather than opening the file:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`. Any static host works.

The repository serves itself from GitHub Pages at
**https://srikipedia.github.io/neuroconjectures/**, with no build step. `.nojekyll` stops Pages
running the files through Jekyll, which would otherwise interfere with `data/`.

To move it to a custom domain later, add a `CNAME` file containing the bare domain and point DNS
at GitHub Pages — four `A` records for an apex domain (185.199.108–111.153), or a `CNAME` record
for a `www` subdomain. Add the file only once DNS resolves: its presence forces the custom domain,
so committing it early makes the `github.io` address redirect somewhere that does not answer.

## Validating

```bash
python3 scripts/validate.py
```

The validator checks that ids are unique and well-formed, that every entry has all six prose
fields, that every tag exists in the taxonomy, that every citation resolves, that no reference is
orphaned, and that titles are claims rather than questions or hedges. CI runs it on every push.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: one conjecture per pull request, a falsifier that
could realistically be observed, and citations by PMID or DOI.

## License

Catalog content (`data/`) is CC BY 4.0. Code is MIT. See [LICENSE](LICENSE).
