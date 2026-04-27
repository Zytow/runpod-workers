# Technical Documentation Template

**Related Rules:** [Edit this list]  
**Last Updated:** [DATE]  
**Status:** [Draft | Review | Final]

---

## Overview

[Brief description of the technical component or system being documented]

---

## Applicable Rules Reference

Use this section to explicitly link your documentation to rules in RULES.md.

### Safety & Compliance Rules

| Rule | Requirement | Verification | Status |
|------|-------------|--------------|--------|
| [A2.1.1] | Student-only design | Design review meeting | ✓ |
| [T14.3.5] | RES bypass relay mandatory | API implementation | ✓ |
| [T14.8.1] | Deactivation point protection | Code review | ✓ |

**Template:** When adding a rule, create a row with:
- `[Rule-ID]` → Link to RULES.md section
- Requirement → What the rule demands
- Verification → How you proved compliance
- Status → ✓ (done), ◐ (in progress), ○ (not started)

### Applicable Technical Rules

- [T11] Electrical Components (if relevant)
- [EV4.3.6] Clearance/Creepage (if EV-related)
- [T14.8] Autonomous System Brake (if AS-enabled)

---

## Design Specification

### Requirements from Rules

**Reference:** [A2.1.1], [T14]

- Must be conceived and designed by student team members
- Any external information treated as discussion of alternatives
- Professionals cannot make design decisions

**Verification Method:**
```
[ ] Design meeting documentation available
[ ] Design review shows student-led decisions
[ ] External consultants listed as advisors only
```

### Technical Specification

[Your technical details here]

---

## Safety Analysis

### Rule Compliance Verification

**Safety Rules Applied:** [T5], [T6], [T13], [IN]

For each applicable rule:

```markdown
### [Rule ID]: [Rule Name]

**Requirement:**
[Quote or paraphrase the requirement]

**How We Meet It:**
[Explain your implementation]

**Evidence:**
- [Link to design document]
- [Link to code review]
- [Link to test results]

**Verified:** [✓ / ◐ / ○]
```

### Hazard Analysis

| Hazard | Risk Level | Mitigation | Rule Reference |
|--------|-----------|-----------|-----------------|
| [Example] | High | [Mitigation strategy] | [A3], [T13] |

---

## Implementation Details

### Code/Design Structure

[Your implementation here]

### Rule Compliance Checklist

Before finalizing, verify:

- [ ] All applicable rules identified in "Applicable Rules Reference"
- [ ] Each rule has corresponding verification method
- [ ] Evidence files linked in compliance table
- [ ] Safety analysis includes all safety-related rules
- [ ] Updated COMPLIANCE_CHECKLIST.md with progress

---

## Testing & Verification

### Test Plan

Reference applicable inspection rules: [IN1], [IN5], [IN11]

```markdown
### Test: [Test Name]

**Rule(s) Verified:** [Rule-ID]

**Procedure:**
1. [Step 1]
2. [Step 2]

**Pass Criteria:**
- [ ] Criterion 1
- ] Criterion 2

**Result:** [Pass / Fail]
```

### Inspection Protocol

For events that require technical inspection ([IN1]-[IN12]):

**Pre-Event Checklist:**
- [ ] Component meets [Rule-ID] specification
- [ ] Test results documented
- [ ] Safety validation complete
- [ ] Inspection-ready documentation prepared

---

## Documentation Quality Checklist

Before submitting:

- [ ] **Rule References:** All applicable rules listed
- [ ] **Evidence:** Each rule has verification/evidence linked
- [ ] **Compliance:** COMPLIANCE_CHECKLIST.md updated
- [ ] **Safety:** Hazard analysis complete
- [ ] **Testing:** Test plans documented
- [ ] **Clarity:** Technical specs unambiguous

---

## Review Sign-Off

| Role | Name | Date | Status |
|------|------|------|--------|
| Technical Lead | | | ○ |
| Safety Officer | | | ○ |
| Project Manager | | | ○ |

---

## Version History

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | [DATE] | Initial version | [NAME] |

---

## Related Documents

- [RULES.md](../RULES.md) — Complete rule framework
- [COMPLIANCE_CHECKLIST.md](../COMPLIANCE_CHECKLIST.md) — Track rule fulfillment
- [Rule Section in RULES.md] → [Link to specific rule]

**Note:** Keep this template brief but complete. Use the "Rule Compliance Verification" section to show HOW you meet each rule, not just that you do.
