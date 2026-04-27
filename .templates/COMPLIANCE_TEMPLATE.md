# Rule Compliance Template

Use this template when tracking rule compliance for a specific subsystem, document, or work package.

---

## Project/Component: [Name]

**Status:** [Draft | In Progress | Review | Complete]  
**Last Updated:** [DATE]  
**Owner:** [Person/Team]  
**Target Completion:** [DATE]

---

## Applicable Rules Summary

**Total Rules to Verify:** [X]  
**Rules Fulfilled:** [Y]  
**Rules In Progress:** [Z]  
**Progress:** [██░░░░░░░] XX%

---

## Detailed Compliance Matrix

### Category: [Rule Category from RULES.md]

| Rule ID | Description | Status | Evidence Link | Owner | Due Date | Notes |
|---------|-------------|--------|---|---|---|---|
| [ID] | [From RULES.md] | [✓/◐/○] | [Link] | [Person] | [Date] | [Comments] |

**How to fill this:**

- **Rule ID:** Copy exact ID from RULES.md (e.g., A2.1.1)
- **Description:** Paraphrase the rule requirement
- **Status:** ✓ = Complete, ◐ = In Progress, ○ = Not Started
- **Evidence Link:** Path to file proving compliance (e.g., `../designs/brake_system.md`, `../tests/safety_analysis.pdf`)
- **Owner:** Person responsible for verifying
- **Due Date:** When this rule verification must be complete
- **Notes:** Any blockers, assumptions, or special circumstances

### Category: [Next Category]

| Rule ID | Description | Status | Evidence Link | Owner | Due Date | Notes |
|---------|-------------|--------|---|---|---|---|
| | | | | | | |

---

## Rule Fulfillment Details

For each rule with status ✓ or ◐, document HOW you meet it:

### [Rule ID]: [Rule Name]

**Rule Text:**
> [Quote or paraphrase from RULES.md]

**How We Fulfill This:**
[Detailed explanation of how this rule is addressed in your design/implementation]

**Evidence Files:**
- [`design_doc.md`](../designs/design_doc.md) — Section 2.3
- [`test_results.pdf`](../tests/test_results.pdf) — Page 5
- [`code_review.md`](../reviews/code_review.md) — Line 45-67

**Verification Method:**
- [ ] Design review by [person/committee]
- [ ] Test performed and documented
- [ ] Code inspection completed
- [ ] External audit/certification (if applicable)

**Status:** ✓ Complete / ◐ In Progress / ○ Not Started

---

## Summary by Status

### ✓ Fulfilled Rules ([Count])

```
[List all rules marked complete with brief summary]

- [A2.1.1] Student-only design → Documented in design_review.md
- [T14.3.5] RES bypass relay → Code implementation verified
```

### ◐ In Progress Rules ([Count])

```
[List rules being worked on with target completion]

- [S3.5.14] Carbon footprint tracking → Due 2026-05-30
- [IN11.1.4] Brake test procedure → Due 2026-06-15
```

### ○ Not Started Rules ([Count])

```
[List rules not yet addressed]

- [A3.*] Rules of Conduct acknowledgment
- [D4.1.3] Skidpad event logistics
```

---

## Blocking Issues

Document any issues preventing rule fulfillment:

| Rule(s) | Issue | Impact | Action | Owner | Due |
|---------|-------|--------|--------|-------|-----|
| [ID] | [Description] | Blocks [other rule] | [Solution] | [Person] | [Date] |

---

## Sign-Off & Approval

This compliance matrix is reviewed and verified by:

| Role | Responsibility | Name | Date | Status |
|------|---|---|---|---|
| **Owner** | Overall accuracy | | | ○ |
| **Technical Lead** | Technical correctness | | | ○ |
| **Compliance Officer** | Rule interpretation | | | ○ |
| **Project Lead** | Project alignment | | | ○ |

---

## Links to Related Documents

- **Master Rules:** [RULES.md](../RULES.md)
- **Master Compliance:** [COMPLIANCE_CHECKLIST.md](../COMPLIANCE_CHECKLIST.md)
- **Technical Doc:** [TECHNICAL_DOCUMENTATION.md](./TECHNICAL_DOCUMENTATION.md)
- **Your Evidence Files:** [Link here]

---

## Update Frequency

- **Weekly:** Update "In Progress" items
- **Bi-weekly:** Review blocking issues
- **Monthly:** Update master COMPLIANCE_CHECKLIST.md
- **At completion:** Mark all rules ✓, request sign-off

---

## Quick Reference: Status Codes

```
Status  Meaning              Next Action
──────  ────────────────────────────────────────────────
✓       Fulfilled            None (verify stays correct)
◐       In Progress          Continue work, update dates
○       Not Started          Assign owner, set deadline
✗       Not Applicable       Remove from tracking
⚠       At Risk             Escalate to project lead
```

---

**How to Use This Template:**

1. **Copy** this template for your subsystem
2. **Fill in** the project name and dates
3. **List** all applicable rules from RULES.md
4. **Mark status** for each rule
5. **Link evidence** to your actual documents
6. **Update weekly** during development
7. **Get sign-off** when all rules are ✓

This keeps compliance visible, auditable, and integrated into your workflow.
