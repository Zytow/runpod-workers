# FastTube Stacks - Project Guidelines

**Version:** 1.0  
**Last Updated:** 2026-04-27  
**Related:** [RULES.md](./RULES.md) | [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md)

---

## Project Overview

FastTube Stacks is a RunPod-based AI worker infrastructure for Formula Student race car development, consisting of:

- **FLUX Klein Worker** — Image generation for design visualization
- **LTX I2V Worker** — Image-to-video generation for vehicle dynamics simulation
- **MCP Server** — Integration with Claude for AI-assisted design

---

## For Claude Code Users

### Key Principles

1. **Rule-First Development** — Every feature must reference applicable rules from RULES.md
2. **Compliance-Driven** — Update COMPLIANCE_CHECKLIST.md with progress
3. **Evidence-Based** — Link implementation to rule verification
4. **Student-Owned** — Maintain [A2.1.1] principle of student team leadership

### How Rules Work in This Project

**When starting a new task:**

1. **Identify applicable rules** from RULES.md sections:
   - Administrative → [A1]-[A6]
   - Technical → [T1]-[T15]
   - Autonomous Systems → [T14], [T15]
   - EV/CV Specific → [EV*], [CV*]
   - Inspections → [IN1]-[IN12]

2. **Reference rules** in your documentation:
   ```
   Related Rules: [A2.1.1], [T14.3.5], [T14.8.1]
   ```

3. **Track compliance** in COMPLIANCE_CHECKLIST.md:
   - Mark status: ✓ (done), ◐ (in progress), ○ (not started)
   - Link evidence files
   - Update owner and due dates

4. **Document evidence** in your code/design:
   - Add rule comments in code
   - Link to RULES.md in documentation
   - Create test cases that verify rule compliance

### Example Workflow

```markdown
# Design: Autonomous System Shutdown

**Related Rules:** [T14], [T14.3.5], [T14.8]

[Your design content]

## Compliance Verification

[T14.3.5] RES Bypass Relay
- **Requirement:** RES bypass relay must be mandatory
- **Implementation:** API parameter `enable_res_bypass=true`
- **Verification:** Unit test in `test_safety.py`
- **Evidence:** [test_safety.py:45-67](../tests/test_safety.py)

[T14.8.1] Deactivation Point Protection
- **Requirement:** Deactivation points must be protected against unintended actuation
- **Implementation:** Redundant safety checks in handler
- **Verification:** Integration test in `test_shutdown.py`
- **Evidence:** [test_shutdown.py](../tests/test_shutdown.py)
```

---

## File Structure

```
fastube-stacks/
├── RULES.md                    ← Complete rule framework
├── COMPLIANCE_CHECKLIST.md     ← Master compliance tracking
├── CLAUDE.md                   ← This file (project guidelines)
├── .templates/
│   ├── TECHNICAL_DOCUMENTATION.md   ← Template with rule integration
│   ├── COMPLIANCE_TEMPLATE.md       ← Template for subsystem compliance
│   └── [other templates]
├── flux-klein-worker/          ← Image generation worker
│   ├── handler.py              ← [A2.1.1] Student-designed implementation
│   ├── DESIGN.md               ← [T14], [T11] compliance documented
│   └── tests/                  ← Verification for rules
├── ltx-i2v-worker/             ← Video generation worker
│   ├── handler.py              ← [A2.1.1] Student-designed implementation
│   ├── DESIGN.md               ← [T14], [EV4.7.3] compliance documented
│   └── tests/                  ← Verification for rules
└── mcp-server/                 ← Claude integration
    └── INTEGRATION.md          ← API safety [T14.8.1] compliance
```

---

## Compliance Rules Checklist

### Before Starting Any New Work

- [ ] Review applicable section in RULES.md
- [ ] Create/update documentation using templates in `.templates/`
- [ ] Reference all applicable rule IDs
- [ ] Document HOW you meet each rule
- [ ] Link to evidence (code, tests, design docs)

### Before Committing Code

- [ ] Code includes comments with rule references: `# [T14.3.5]`
- [ ] Docstrings mention applicable rules
- [ ] Tests verify rule compliance
- [ ] Documentation updated with evidence links

### Before Marking Rule as Complete (✓)

- [ ] Implementation is complete
- [ ] Testing shows compliance
- [ ] Documentation exists with rule reference
- [ ] Evidence linked in COMPLIANCE_CHECKLIST.md
- [ ] Responsible person reviewed it

### Weekly

- [ ] Review COMPLIANCE_CHECKLIST.md
- [ ] Update status of in-progress items
- [ ] Identify blocking issues
- [ ] Escalate delayed items

---

## Key Rules for This Project

### Administrative [A]

| Rule | Focus |
|------|-------|
| [A2.1.1] | **Student-only design** — All code must be student-designed |
| [A2.1.3] | **No external design decisions** — Decisions stay with students |
| [A2.1.4] | **Fabrication ownership** — Students implement where possible |

**Implication:** Design decisions in code reviews, architecture discussions, and documentation should emphasize student leadership. External consultants can advise but not decide.

### Technical [T]

| Rule | Focus |
|------|-------|
| [T14] | **Autonomous System requirements** — Safety for self-driving vehicles |
| [T14.3.5] | **RES bypass relay mandatory** — Emergency stop must be implementable |
| [T14.8] | **Deactivation point protection** — Prevent accidental system activation |

**Implication:** Any autonomous features must include emergency stop capability and fail-safe design.

### Electrical [EV/CV]

| Rule | Focus |
|------|-------|
| [T11] | **Electrical safety** — Power delivery and grounding |
| [EV4.7.3] | **Voltage rating compliance** — GPU power supplies must meet specs |

**Implication:** RunPod resource allocation must respect electrical specifications.

### Inspections [IN]

| Rule | Focus |
|------|-------|
| [IN1]-[IN12] | **Technical inspections** — Vehicles must pass inspection series |

**Implication:** When approaching vehicle build phase, design must anticipate inspection requirements.

---

## Documentation Standards

### Every Technical Document Must Include

1. **Rule References** (top of document)
   ```
   Related Rules: [A2.1.1], [T14.3.5], [EV4.7.3]
   ```

2. **Compliance Section** (before code/design details)
   ```
   ## Compliance with [Rule-ID]
   
   **Requirement:** [What the rule demands]
   **Our Implementation:** [How we achieve it]
   **Verification:** [How we prove it]
   ```

3. **Evidence Links** (in conclusion)
   ```
   **Evidence of Compliance:**
   - Code: [filename:line-range]
   - Tests: [test_file.py::test_function]
   - Design: [DESIGN.md#section]
   ```

4. **Checklist Update** (final step)
   - Update COMPLIANCE_CHECKLIST.md status
   - Link to this documentation as evidence
   - Assign owner and due date

---

## Common Scenarios

### Scenario: Adding a New Safety Feature

1. **Identify rule:** Search RULES.md for related rule ID
2. **Design doc:** Create design doc with [Rule-ID] header
3. **Code:** Add `# [Rule-ID]` comments in implementation
4. **Test:** Write test named `test_[rule_id]_*`
5. **Document:** Update COMPLIANCE_CHECKLIST.md with link to design doc and test
6. **Verify:** Confirm rule requirement is met by your implementation

**Example:**
```python
# [T14.3.5] RES bypass relay must be mandatory
def handler(job):
    if not job['input'].get('enable_res_bypass', False):
        raise ValueError("[T14.3.5] RES bypass relay is mandatory")
```

### Scenario: Designing New Subsystem

1. **Use template:** Copy from `.templates/TECHNICAL_DOCUMENTATION.md`
2. **List rules:** In "Applicable Rules Reference" section
3. **Design:** Add "Rule Compliance Verification" subsection
4. **Test:** Include "Testing & Verification" section
5. **Track:** Create entry in COMPLIANCE_CHECKLIST.md
6. **Link:** Point main compliance document to your design doc as evidence

### Scenario: Adding a New Event/Task

1. **Review event rules:** Look in [S1]-[S4] (static) or [D1]-[D9] (dynamic)
2. **Create checklist:** Copy `.templates/COMPLIANCE_TEMPLATE.md`
3. **List requirements:** One row per rule
4. **Assign owner:** Person responsible for that rule
5. **Track progress:** Update weekly
6. **Verify complete:** All rules ✓ before event

---

## Tools & Integration

### With Claude Code

When Claude Code assists with this project:

**Before starting work:**
```
Review RULES.md and identify applicable rules [X], [Y], [Z]
```

**During implementation:**
```
Add rule references to code/docs with [Rule-ID] format
```

**Completing work:**
```
Update COMPLIANCE_CHECKLIST.md:
- Mark rule status
- Link evidence file
- Verify verification method
```

### GitHub Integration

**In commit messages:**
```
[A2.1.1] [T14.3.5] Add RES bypass relay implementation

Addresses rule requirements for student-designed autonomous shutdown.
See DESIGN.md for compliance details.

Related: COMPLIANCE_CHECKLIST.md#T14.3.5
```

**In PR descriptions:**
```
## Rules Compliance

- [A2.1.1] Student-only design ✓
- [T14.3.5] RES bypass mandatory ✓
- [T14.8.1] Deactivation protection ✓

Evidence: [Link to DESIGN.md]
```

---

## Roles & Responsibilities

| Role | Rule References | Responsibility |
|------|---|---|
| **Technical Lead** | [T1]-[T15], [IN] | Design compliance, testing |
| **Safety Officer** | [A3], [T13], [T14], [IN] | Safety requirements verification |
| **Project Manager** | [A1]-[A6] | Administrative compliance, deadlines |
| **Code Reviewer** | [A2.1.3], [A2.1.4] | Student-led design verification |
| **Sustainability Lead** | [S3] | Emissions, carbon footprint tracking |

---

## Questions & Escalation

**When unsure about a rule:**
1. Read the rule in RULES.md (context section provides clarity)
2. Check COMPLIANCE_CHECKLIST.md for how it's being addressed elsewhere
3. Look at relevant template for example compliance approach
4. If still unclear → Escalate to Technical Lead

**When a rule seems impossible to meet:**
1. Document the blocker in COMPLIANCE_CHECKLIST.md "Blocking Issues"
2. Note the rule(s) affected
3. Propose alternative approach if possible
4. Escalate to Project Manager for decision

---

## References

| Document | Purpose |
|----------|---------|
| [RULES.md](./RULES.md) | Complete rule framework from Formula Student Rules 2025 v1.1 |
| [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) | Master tracking of all rule fulfillment |
| [.templates/TECHNICAL_DOCUMENTATION.md](.templates/TECHNICAL_DOCUMENTATION.md) | How to document rules in your technical work |
| [.templates/COMPLIANCE_TEMPLATE.md](.templates/COMPLIANCE_TEMPLATE.md) | How to track compliance for a subsystem |
| [README.md](./README.md) | Project overview and technical details |

---

**Version History:**

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-04-27 | Initial framework with rule integration |

---

**Last Updated:** 2026-04-27  
**Next Review:** 2026-05-15
