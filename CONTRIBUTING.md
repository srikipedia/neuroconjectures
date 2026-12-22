# Contributing a conjecture

One conjecture per pull request. Add an object to `data/conjectures.json` and run
`python3 scripts/validate.py` before opening it.

## The bar

An entry is ready when all five of these hold.

1. **It is a claim, not a question.** State what is the case. Titles ending in a question mark are
   rejected by the validator, as are hedges like "plays a role in".
2. **It commits to something.** Prefer a claim with a direction, a magnitude or a comparison —
   "more than a quarter", "before single-cell grid scores fall to chance", "in rodent but not in
   human". A claim that could absorb any result is not a conjecture.
3. **The falsifier is decisive.** Write the observation that would make you retire the entry. If
   the honest answer is "we would reinterpret it", the claim needs sharpening.
4. **It is not already settled.** Search the literature before proposing. An entry that a 2019
   paper already answered belongs in the issue tracker, not the catalog.
5. **The test is feasible with current or near-term methods.** Name the methods.

## Writing the stakes

`stakes` answers one question: **what changes if this holds?** It is the field a reader uses to
decide whether the entry is worth a year of their life, so it carries as much weight as the claim.

Name what would have to be revised — a method that measures the wrong variable, a model class that
would be validated or discarded, a therapeutic target that would move, a body of literature that
would turn out confounded. Be concrete about which one.

Do not restate the claim in grander words. "This would transform our understanding of memory" says
nothing; "every engram manipulation that targets neurons alone would be incomplete" names the
consequence. If the honest answer is that little would change, the entry is a detail, not a
conjecture worth cataloguing.

## Required fields

| Field | What goes in it |
|---|---|
| `id` | `NC-` plus four digits, next free number |
| `title` | The claim, one sentence |
| `card` | A short handle, a few words |
| `status` | `open` for new entries |
| `claim` | The precise statement, with its quantitative commitment |
| `stakes` | What changes if it holds — see below |
| `evidence` | What published work motivates it, and what that work actually showed |
| `falsifier` | The observation that would prove it wrong |
| `test` | The experiment that would settle it |
| `tractability` | `{ "effort": …, "requires": […] }` — see below |
| `domains`, `regions`, `species`, `scales`, `modalities` | Terms from `data/taxonomy.json` only |
| `refs` | PMIDs present in `data/references.json` |

## Judging tractability

`tractability` exists so a reader can filter the catalog down to what their own lab could start.
Two parts, both from `data/taxonomy.json`:

- **`effort`** — `months` (existing methods and existing or public data, one person inside a year),
  `project` (a PhD or postdoc project), or `programme` (several labs, a new method, or access that
  takes years to secure).
- **`requires`** — what actually gates the test: live human tissue, non-human primates, transgenic
  lines, volume EM, large compute, germline editing in a non-model species, a method nobody has
  built yet. Use `["none-special"]` only when a competent lab could start with standard equipment
  and no special access; it cannot be combined with other terms.

Rate the test you wrote in `test`, not an idealised version of it. If the decisive experiment needs
resected human cortex, the entry needs `human-tissue` however many mouse experiments could
approximate it. Over-optimistic ratings are the fastest way to make this field useless.

## Citations

Cite by PMID. Add the reference to `data/references.json` with metadata retrieved from PubMed
rather than typed by hand — `scripts/add_reference.py` does this if you have network access, and
the fields are `pmid`, `doi`, `title`, `journal`, `year`, `first_author`, `n_authors`, `url`.

Write the `evidence` field so it is clear what the cited authors reported and what the catalog is
adding. Never phrase it so a reader could think the authors made the conjecture.

## Changing an entry's status

Status changes need a citation to the work that justifies them.

- `under-test` — a lab has publicly registered or begun a decisive test. Link it.
- `supported` / `refuted` — a decisive test has reported. Link the paper or preprint, and say in
  the pull request why the result is decisive rather than suggestive.
- `retired` — the entry was ill-posed, duplicated another, or was already settled in the
  literature. Say which, and leave the entry in place with its reason. Retired entries are part of
  the record.

A refuted conjecture is a success of the catalog, not an embarrassment to it.

## Adding vocabulary

Facet terms are controlled. To add one, include the taxonomy change in your pull request and say
why no existing term fits. Terms should be ones a researcher would use to find work, not labels for
a single entry.

## Scope

Any level from molecules to behaviour, any species, any method. Clinical claims about treating
patients are out of scope — this catalog is about mechanism, and a claim phrased as a
recommendation for patient care belongs in a clinical evidence framework instead.
