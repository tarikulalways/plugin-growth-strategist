# Report template

Every report is written for a non-technical product owner. Save it to `growth/reports/<name>.md` and use exactly these sections, in this order. Skip a section only by writing "Not applicable for this report" and why.

```
# <Report title>
Date: <YYYY-MM-DD> · Phase: <phase> · Evidence freshness: <dates>

## 1. Executive Summary          (max 8 lines: what we found, what matters most)
## 2. What Was Investigated      (scope, what was NOT investigated)
## 3. Evidence and Sources       (list with URLs / file paths, dates, sample sizes)
## 4. Key Findings               (each labelled FACT / OBSERVATION / HYPOTHESIS, NEW or known)
## 5. Customer Pain Points
## 6. Product Validation         (SOLVED / PARTIALLY SOLVED / NOT SOLVED / UNVERIFIED)
## 7. Competitor Comparison      (where relevant)
## 8. Website Content Coverage   (FULLY / PARTIALLY COVERED / MISSING / INCORRECT OR UNSUPPORTED)
## 9. Identified Gaps
## 10. Recommendations           (table below)
## 11. Priority                  (CRITICAL / HIGH / MEDIUM / LOW, with the reason)
## 12. Expected Customer Benefit
## 13. Implementation Complexity (LOW / MEDIUM / HIGH, and which repo is touched)
## 14. Risks and Limitations     (missing access, small samples, stale data)
## 15. Approval Required         (exact commands the user can type)
## 16. Recommended Next Command
```

Recommendation table (IDs come from `pgs.py rec-add`, never invent your own):

| ID | Priority | WHY (evidence) | WHAT changes | HOW it helps the customer | Complexity |
|---|---|---|---|---|---|

Rules
- No generic advice ("improve SEO"). Name the page, the text, the evidence and the change.
- Sections that do not apply to a phase may be short, but the numbering stays.
- Approval section must say: nothing is changed until the user approves, and implementation needs `/implement`.
