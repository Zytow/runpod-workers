# Rules Management System - Architecture & Workflows

This document explains how the rules framework is structured and how to use it effectively.

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                   RULES MANAGEMENT SYSTEM                    │
└─────────────────────────────────────────────────────────────┘

┌─ Core Framework ────────────────────────────────────────────┐
│                                                               │
│  RULES.md                                                     │
│  └─ 133-page Formula Student Rules 2025 v1.1                 │
│     Organized by: A(Admin), T(Tech), CV, EV, IN, S(Static), D(Dynamic)
│     ~180 individual rules across 9 categories                │
│                                                               │
│  COMPLIANCE_CHECKLIST.md                                      │
│  └─ Master tracking of all 51 applicable rules               │
│     Status: ✓(done), ◐(progress), ○(pending), ✗(N/A)       │
│     For each rule: Evidence link, Owner, Due date            │
│                                                               │
│  CLAUDE.md                                                    │
│  └─ How rules integrate into your daily work                 │
│     Guidelines, workflows, examples                          │
│                                                               │
│  RULES_INDEX.md                                              │
│  └─ Navigation & quick reference                            │
│                                                               │
└─────────────────────────────────────────────────────────────┘

┌─ Templates ─────────────────────────────────────────────────┐
│                                                               │
│  .templates/TECHNICAL_DOCUMENTATION.md                        │
│  └─ For design docs, specs, implementation guides            │
│     Structure: Rules → Implementation → Verification         │
│                                                               │
│  .templates/COMPLIANCE_TEMPLATE.md                            │
│  └─ For subsystem-level compliance tracking                  │
│     One per work package or major component                  │
│                                                               │
└─────────────────────────────────────────────────────────────┘

┌─ Your Project Documents ────────────────────────────────────┐
│                                                               │
│  Example:                                                     │
│  flux-klein-worker/DESIGN.md                                  │
│  ├─ References rules: [A2.1.1], [T14.3.5]                   │
│  ├─ Shows compliance: Implementation for each rule           │
│  └─ Links evidence: Code, tests, verification               │
│                                                               │
│  Tracked in COMPLIANCE_CHECKLIST.md:                          │
│  └─ Evidence: flux-klein-worker/DESIGN.md#compliance        │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## Workflow: From Rule to Verified Implementation

### Phase 1: Identify Rules (When Starting New Work)

```
Step 1: Understand the task
  "Implement autonomous system shutdown safety"

Step 2: Search RULES.md for applicable rules
  Find: [T14] (Autonomous System)
  Find: [T14.3.5] (RES bypass relay mandatory)
  Find: [T14.8.1] (Deactivation point protection)

Step 3: List rules in your task/document
  "Related Rules: [T14.3.5], [T14.8.1]"

Step 4: Check COMPLIANCE_CHECKLIST.md status
  [T14.3.5] Status: ◐ (In Progress)
  [T14.8.1] Status: ○ (Not Started)
```

### Phase 2: Implement Rule Compliance

```
Step 1: Create/update documentation using template
  Copy: .templates/TECHNICAL_DOCUMENTATION.md
  Add: Your design and implementation details

Step 2: Implement in code
  Add rule references: # [T14.3.5]
  Write implementation that satisfies rule

Step 3: Create tests to verify compliance
  def test_t14_3_5_res_bypass_mandatory():
      """Verify RES bypass is mandatory per [T14.3.5]"""

Step 4: Document evidence
  In your doc: [Evidence: handler.py:42-48, test_safety.py]

Step 5: Commit with rule reference
  "Implement [T14.3.5] RES bypass relay safety check"
```

### Phase 3: Track in Master Compliance

```
Step 1: Update COMPLIANCE_CHECKLIST.md
  Status: ◐ → ✓ (when complete)
  Evidence: → Link to your design doc and test

Step 2: Keep status updated
  Weekly: ◐ items show progress
  Completion: ○ → ◐ → ✓

Step 3: Final verification
  All requirements met ✓
  Evidence linked ✓
  Tests passing ✓
  Owner reviewed ✓
```

### Phase 4: Maintain Compliance

```
Weekly: Review in-progress items
  Are ◐ items on track?
  Update target dates if needed
  Identify blockers

Monthly: Full compliance audit
  Overall progress toward 100%
  Highlight at-risk items ⚠
  Update due dates

Before events: Pre-event compliance check
  All applicable rules for event ✓
  Evidence complete ✓
  Team trained on requirements ✓
```

---

## Using the Templates

### Template 1: Technical Documentation

**When to use:** Creating design docs, specs, implementation guides

**Structure:**
```
Document Header
  ├─ Related Rules: [List all applicable rules]
  └─ Status: Draft/Review/Final

Overview Section
  └─ Brief description of what you're documenting

Applicable Rules Reference
  └─ Table of rules with verification methods

Design Specification
  └─ Your technical content

Rule Compliance Verification
  └─ For each rule: Requirement → Implementation → Evidence

Testing & Verification
  └─ How you prove compliance

Documentation Quality Checklist
  └─ Final verification before submission

Review Sign-Off
  └─ Approval by stakeholders
```

**File location:** `.templates/TECHNICAL_DOCUMENTATION.md` → Copy and fill

### Template 2: Compliance Checklist

**When to use:** Tracking rule compliance for a subsystem or work package

**Structure:**
```
Project/Component Header
  └─ Owner, status, target completion

Applicable Rules Summary
  └─ Total rules, fulfilled count, progress bar

Detailed Compliance Matrix
  └─ One row per rule with status, evidence, owner, due date

Rule Fulfillment Details
  └─ For each rule: Text → Implementation → Evidence

Summary by Status
  └─ Lists of ✓ (done), ◐ (progress), ○ (not started)

Blocking Issues
  └─ Document anything preventing progress

Sign-Off & Approval
  └─ Verification by technical/compliance leads
```

**File location:** `.templates/COMPLIANCE_TEMPLATE.md` → Copy for each component

---

## Integration Points

### In Code Comments

```python
# [T14.3.5] RES bypass relay is mandatory per Formula Student Rules
# See RULES.md#T14 for full requirement
def validate_res_bypass(config):
    if not config.get('enable_res_bypass', False):
        raise ValueError("[T14.3.5] RES bypass is mandatory")
```

### In Code Docstrings

```python
def handler(job):
    """
    Autonomous system handler with safety features.
    
    Related Rules:
    - [A2.1.1]: Student-designed implementation
    - [T14.3.5]: RES bypass relay is mandatory
    - [T14.8.1]: Deactivation point protection
    
    See DESIGN.md for compliance details.
    """
```

### In Test Files

```python
class TestSafety:
    """Tests for autonomous system safety compliance.
    
    Related Rules: [T14], [T14.3.5], [T14.8.1]
    """
    
    def test_t14_3_5_res_bypass_mandatory(self):
        """Verify [T14.3.5] requirement: RES bypass must be mandatory."""
        assert handler(no_res_bypass()) raises ValueError
        assert handler(with_res_bypass()) succeeds
```

### In Git Commits

```
[A2.1.1] [T14.3.5] Implement RES bypass safety mechanism

Student-designed autonomous system shutdown per [A2.1.1].
Implements mandatory RES bypass relay per [T14.3.5].
Protects deactivation points per [T14.8.1].

See DESIGN.md#Compliance for details.
Related: COMPLIANCE_CHECKLIST.md#T14.3.5
```

### In Documentation Links

```markdown
# Design Document

**Related Rules:** [A2.1.1], [T14.3.5], [T14.8.1]  
**Status:** ✓ Complete  
**Evidence:** [See COMPLIANCE_CHECKLIST.md](../COMPLIANCE_CHECKLIST.md)

## Compliance Verification

[T14.3.5] RES Bypass Relay
- **Requirement:** Mandatory per Formula Student Rules
- **Implementation:** [handler.py:42-48](../handler.py)
- **Test:** [test_safety.py::test_res_bypass](../tests/test_safety.py)
- **Status:** ✓ Complete
```

---

## Tracking Examples

### Example 1: Feature Development

```
TASK: Implement Emergency Stop System

Step 1: Identify Rules
  Search RULES.md → Find [T14], [T14.3.5], [T14.8.1]

Step 2: Create Design Doc
  Copy TECHNICAL_DOCUMENTATION.md template
  Add rules to "Applicable Rules Reference"
  Document implementation for each rule

Step 3: Implement in Code
  handler.py → Add [T14.3.5] RES bypass check
  handler.py → Add [T14.8.1] deactivation protection
  tests/safety.py → Write tests for each requirement

Step 4: Update COMPLIANCE_CHECKLIST.md
  [T14.3.5] Status: ○ → ✓
  [T14.3.5] Evidence: handler.py & test_safety.py
  [T14.8.1] Status: ○ → ✓
  [T14.8.1] Evidence: handler.py & test_safety.py

Result: Two rules fulfilled with evidence, tests passing
```

### Example 2: Subsystem Tracking

```
PROJECT: FLUX Klein Worker Image Generation

Step 1: Copy COMPLIANCE_TEMPLATE.md
  Name: flux-klein-compliance.md
  Owner: Image Team Lead
  Status: In Progress

Step 2: List Applicable Rules
  [A2.1.1] Student design
  [A2.1.3] No external decisions
  [T14] Safety (if involved in autonomy)

Step 3: Update Weekly
  Week 1: [A2.1.1] ◐, [A2.1.3] ✓
  Week 2: [A2.1.1] ✓, all rules complete

Step 4: Link in Master
  COMPLIANCE_CHECKLIST.md points to flux-klein-compliance.md

Result: Full visibility into component compliance
```

### Example 3: Event Preparation

```
EVENT: Engineering Design Event (EDE)

Rules: [S4] Engineering Design Event

Step 1: Review Event Rules
  Read RULES.md#S4 carefully
  List all requirements

Step 2: Create Event Checklist
  Copy COMPLIANCE_TEMPLATE.md
  One row per requirement

Step 3: Track Progress
  Week 1: 0/5 requirements complete
  Week 2: 2/5 requirements complete
  Week 3: 5/5 requirements complete ✓

Step 4: Prepare for Event
  All ✓ rules verified
  All evidence documented
  Team trained on requirements

Result: Event-ready compliance
```

---

## Status Codes & Meanings

### Rule Status

| Code | Status | Meaning | Next Action |
|------|--------|---------|-------------|
| **✓** | Fulfilled | Complete with evidence | Maintain & verify stays correct |
| **◐** | In Progress | Actively being worked on | Continue work, update dates |
| **○** | Not Started | Not yet addressed | Assign owner, set deadline |
| **✗** | Not Applicable | Doesn't apply to this project | Remove from tracking |
| **⚠** | At Risk | Deadline at risk | Escalate to manager |

### Verification Status

| Status | Meaning |
|--------|---------|
| No evidence | Rule implemented but not proven |
| Evidence linked | Rule implemented and proven |
| Tests passing | Automated verification of compliance |
| Reviewed | Human review completed |
| Approved | Technical/compliance lead sign-off |

---

## Common Patterns

### Pattern 1: Rule Directly Applies (✓ Easy)

```
Rule: [T14.3.5] RES bypass relay is mandatory
Our Code: handler.py checks enable_res_bypass parameter
Test: test_safety.py verifies it's mandatory
Evidence: Link test file in COMPLIANCE_CHECKLIST.md
Status: ✓ Complete
```

### Pattern 2: Rule Partially Applies (◐ Medium)

```
Rule: [IN11.1.4] Vehicle must continue driving after brake test
Our Design: Software doesn't interact with brakes (hardware-only)
Status: ✗ Not Applicable (will apply when building physical vehicle)
```

### Pattern 3: Rule Needs Interpretation (⚠ Complex)

```
Rule: [A2.1.1] Student team must conceive, design, fabricate vehicle
Our Team: Students designed, but used external code libraries
Status: ◐ In Progress (need to clarify what counts as "student design")
Action: Escalate to Technical Lead for ruling
```

### Pattern 4: Rule Blocking Progress (⚠ Escalate)

```
Rule: [A3.*] Team conduct rules
Status: ○ Not Started
Blocker: No team conduct rules document provided
Action: Escalate to Project Manager to create rules document
```

---

## Maintenance

### Weekly Maintenance

```
Monday 9am: Compliance Review Meeting

1. Review COMPLIANCE_CHECKLIST.md
2. Update all ◐ items with progress
3. Identify at-risk items (⚠)
4. Adjust due dates if needed
5. Record blockers

Time: 30 minutes
Owner: Tech Lead
```

### Monthly Maintenance

```
Last Friday of Month: Full Audit

1. Overall completion percentage
2. Rules by category status
3. Evidence quality review
4. Due date adjustments
5. Quarterly planning

Time: 60 minutes
Owner: Project Manager
Attendees: Tech Lead, Compliance Officer
```

### Before Major Events

```
1 Week Before Event: Event Compliance Check

1. All event-specific rules ✓
2. All evidence present
3. Team trained
4. Procedures documented
5. Final approval

Time: 90 minutes
Owner: Event Coordinator
```

---

## Quick Reference Cards

### Starting a New Task

1. Search RULES.md for applicable rules
2. Note rule IDs
3. Add to your documentation
4. Implement to satisfy rules
5. Write tests to prove compliance
6. Link evidence in COMPLIANCE_CHECKLIST.md

### Completing a Rule

1. Implementation done ✓
2. Tests passing ✓
3. Documentation updated ✓
4. Evidence linked ✓
5. Reviewed by stakeholder ✓
6. Mark ✓ in COMPLIANCE_CHECKLIST.md ✓

### Weekly Check-In

- [ ] How many ◐ items made progress?
- [ ] Any new blockers?
- [ ] Due dates still realistic?
- [ ] Update COMPLIANCE_CHECKLIST.md

---

## Troubleshooting

### Problem: Rule is unclear

**Solution:** 
1. Read rule in context in RULES.md (includes explanation)
2. Check COMPLIANCE_CHECKLIST.md for how others handle it
3. Look at related templates for examples
4. Escalate to Technical Lead if still unclear

### Problem: Rule doesn't apply to our work

**Solution:**
1. Mark as ✗ (Not Applicable) in COMPLIANCE_CHECKLIST.md
2. Document why in Notes column
3. Revisit quarterly (may become relevant later)

### Problem: Blocked by missing prerequisite

**Solution:**
1. Document in COMPLIANCE_CHECKLIST.md "Blocking Issues"
2. List which rule(s) are blocked
3. Escalate to Project Manager
4. Update due dates once blocker resolved

### Problem: Evidence seems incomplete

**Solution:**
1. Verify all three parts present:
   - Implementation (code/design)
   - Verification (tests/validation)
   - Documentation (linked in compliance doc)
2. Add missing evidence before marking ✓
3. Get stakeholder review

---

## Related Documents

- [RULES.md](./RULES.md) — Complete rule framework
- [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) — Master tracking
- [CLAUDE.md](./CLAUDE.md) — Integration guidelines
- [RULES_INDEX.md](./RULES_INDEX.md) — Quick navigation
- [.templates/](./templates/) — Document templates

---

**Version:** 1.0  
**Last Updated:** 2026-04-27  
**Next Review:** 2026-05-15
