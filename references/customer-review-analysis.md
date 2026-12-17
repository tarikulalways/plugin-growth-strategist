# Customer review analysis

Sources: WordPress.org reviews and support forums (public pages), competitor sites, and any public review page reachable without logging in.

## Sampling
1. For each competitor read reviews at every rating: 1, 2, 3, 4, 5 stars. Prioritise 1-3 stars for problems; read 4-5 stars for what customers value and why they chose it.
2. Target `research.review_sample_target` reviews per competitor when they exist; read all if fewer. Record the real number read and the total available.
3. Read the support forum for the last ~12 months: unresolved threads, repeated questions, and "how do I" threads (these show content gaps).
4. Note reviewer replies from the vendor: they show how the competitor handles the problem.

## Per useful review capture
1. Problem experienced. 2. Why they needed the plugin. 3. Solution expected. 4. Did the competitor solve it. 5. What they liked. 6. What disappointed them. 7. Feature or improvement requested. 8. Recurring or isolated (count similar). 9. Possible product opportunity. 10. Could our plugin solve it (leave as a question for `/product-audit`; do not assume).
Plus: URL, rating, date, short excerpt, class from [pain-point-classification](pain-point-classification.md).

## Hygiene
- Do not treat one review as market proof. Count independent reviewers.
- Ignore reviews that are only about unrelated issues (theme, host) unless they reveal compatibility pain.
- Flag possible fake or incentivised reviews rather than counting them.
- Keep quotes short; paraphrase the rest.
- Store raw observations in `growth/evidence/reviews.md` so later phases can reuse them without re-reading.
