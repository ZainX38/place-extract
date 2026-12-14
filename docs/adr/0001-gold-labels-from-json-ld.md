# Gold Labels come from the page's own JSON-LD, which is scrubbed before extraction

We get the evaluation labels for free by using each Page's schema.org JSON-LD as the Gold Label, instead of labelling by hand. This only works if extractors cannot see the answer. So every form of structured markup (JSON-LD, microdata, RDFa, meta/OpenGraph tags) is removed, and a test fails if any Leak survives. Fields whose Gold Label does not appear in the Visible Text are counted as not answerable and left out of scoring. A Gold Audit of 50 Pages measures how trustworthy the labels are.

## Consequences

- Label quality is limited by how well site owners maintain their JSON-LD. The Gold Audit figure has to be reported next to every result.
- The corpus is biased towards sites that publish JSON-LD.
