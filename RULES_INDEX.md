# FastTube Stacks - Rules & Compliance Index

Quick navigation for the entire rules framework system.

---

## 🎯 Start Here

### New to This Project?

1. **Read first:** [CLAUDE.md](./CLAUDE.md) — Project guidelines and how rules integrate
2. **Understand rules:** [RULES.md](./RULES.md) — Complete rule framework (133 pages)
3. **Check status:** [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) — What's done, what's open
4. **Create docs:** Use templates in `.templates/` — Copy and fill with your content

### Quick Compliance Check

```
Current Status: 13/51 rules complete (25%)

Administrative Regulations:   4/10  (40%)  ████░░░░░░
Technical Requirements:       6/15  (40%)  ████░░░░░░
Electrical Systems (EV):      2/8   (25%)  ██░░░░░░░░
Inspections:                  0/8   (0%)   ░░░░░░░░░░
Static Events:                1/5   (20%)  ██░░░░░░░░
Dynamic Events:               0/5   (0%)   ░░░░░░░░░░
```

[→ Full status in COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md)

---

## 📋 Rules Framework

### Core Documents

| Document | Purpose | Status |
|----------|---------|--------|
| **[RULES.md](./RULES.md)** | Complete Formula Student Rules 2025 v1.1, organized by category | ✓ Complete |
| **[COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md)** | Master tracking: which rules are done, in progress, or pending | ◐ 25% |
| **[CLAUDE.md](./CLAUDE.md)** | How to use rules in your daily work; integration guidelines | ✓ Complete |
| **RULES_INDEX.md** | This file — navigation and quick reference | ✓ Complete |

### Templates for Your Work

| Template | Use When | Quick Link |
|----------|----------|-----------|
| **TECHNICAL_DOCUMENTATION.md** | Writing design docs, specs, or implementation guides | [→ Open](.templates/TECHNICAL_DOCUMENTATION.md) |
| **COMPLIANCE_TEMPLATE.md** | Tracking rule compliance for a subsystem or work package | [→ Open](.templates/COMPLIANCE_TEMPLATE.md) |

---

## 🔍 Find Rules by Topic

### Rule Categories (From RULES.md)

```
A  — Administrative Regulations           [A1-A6]
T  — General Technical Requirements       [T1-T15]
CV — Internal Combustion Engine Vehicles  [CV1-CV5]
EV — Electric Vehicles                    [EV1-EV9]
IN — Technical Inspections                [IN1-IN12]
S  — Static Events                        [S1-S4]
D  — Dynamic Events                       [D1-D9]
```

### Rules by Topic

**Most Important for This Project:**

| Topic | Rules | Key Points |
|-------|-------|-----------|
| **Student Design** | [A2.1.1], [A2.1.3] | Students lead all design decisions; professionals advise only |
| **Safety & Autonomous Systems** | [T14], [T14.3.5], [T14.8.1] | RES bypass mandatory; deactivation points protected |
| **Electrical Safety** | [T11], [EV3], [EV4] | Voltage/grounding specs for GPU power supplies |
| **Environmental** | [S3], [S3.5.14], [S3.7] | Carbon footprint tracking and emissions reporting |

**Less Critical Right Now (Hardware-Focused):**

| Topic | Rules | Why Not Yet |
|-------|-------|-----------|
| **Physical Safety** | [T5], [T6], [T13] | Apply when building actual race vehicle |
| **Chassis Design** | [T2], [T3], [T4] | Software workers don't need mechanical specs |
| **Inspections** | [IN5]-[IN12] | Required for vehicle inspection, not for software |
| **Driver Equipment** | [T13] | Applies to physical driver safety gear |

---

## ✅ Compliance Tracking

### Current Status by Category

**Detailed breakdown with owners and due dates:**

[→ See COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md)

**Priority Actions (Next 30 Days):**

- [ ] A3: Team conduct acknowledgment (Due 2026-05-05)
- [ ] A4: Team composition documentation (Due 2026-05-10)
- [ ] A5: VSV deadline understanding (Due 2026-05-10)
- [ ] S3.5.5: CCBOM template with emissions (Due 2026-05-15)

**At Risk (Approaching Deadline):**

- ⚠ A2.1.1: Student design policy → Due 2026-05-10
- ⚠ A2.1.4: Fabrication task assignments → Due 2026-05-20

---

## 📚 How to Integrate Rules Into Your Work

### In Documentation (Technical Docs, Design Specs, etc.)

**Use this structure:**

```markdown
# Your Document Title

**Related Rules:** [A2.1.1], [T14.3.5], [T14.8.1]

[Your content...]

## Compliance Verification

### [Rule-ID]: Rule Name

**Requirement:** [What the rule demands]
**Our Implementation:** [How we meet it]
**Verification:** [How we prove it]
**Evidence:** [Link to code/tests/design]

Status: [✓ / ◐ / ○]
```

[→ Full template with examples](.templates/TECHNICAL_DOCUMENTATION.md)

### In Code (Comments, Docstrings, Tests)

**Reference rules in code:**

```python
def handler(job):
    # [A2.1.1] Student-designed autonomous system
    # [T14.3.5] RES bypass relay is mandatory
    
    if not job['input'].get('enable_res_bypass', False):
        raise ValueError("RES bypass is mandatory per [T14.3.5]")
    
    # [T14.8.1] Protect deactivation points
    validate_deactivation_points(job)
```

**Test files verify compliance:**

```python
def test_t14_3_5_res_bypass_mandatory():
    """Verify [T14.3.5]: RES bypass relay must be mandatory"""
    with pytest.raises(ValueError):
        handler({'input': {}})  # Missing enable_res_bypass
    
    result = handler({'input': {'enable_res_bypass': True}})
    assert result['status'] == 'success'
```

**Update COMPLIANCE_CHECKLIST.md:**

Point the evidence column to: `test_safety.py::test_t14_3_5_res_bypass_mandatory`

### In Commits

**Example commit message:**

```
[A2.1.1] [T14.3.5] Implement RES bypass relay safety mechanism

- Student-designed implementation per [A2.1.1]
- Mandatory RES bypass per [T14.3.5]
- Unit tests verify deactivation protection per [T14.8.1]

Evidence: See DESIGN.md for compliance details
Related: COMPLIANCE_CHECKLIST.md#T14.3.5
```

---

## 🛠️ Using Templates

### When to Use Templates

| Situation | Template | Link |
|-----------|----------|------|
| Writing design document or spec | TECHNICAL_DOCUMENTATION.md | [→](.templates/TECHNICAL_DOCUMENTATION.md) |
| Tracking a subsystem's compliance | COMPLIANCE_TEMPLATE.md | [→](.templates/COMPLIANCE_TEMPLATE.md) |
| Starting a new subproject | COMPLIANCE_TEMPLATE.md | [→](.templates/COMPLIANCE_TEMPLATE.md) |

### How to Use

1. **Copy the template** to your working directory
2. **Fill in the blanks** (rule IDs, descriptions, etc.)
3. **Link evidence** to your actual files (code, tests, docs)
4. **Update COMPLIANCE_CHECKLIST.md** with link to your compliance doc
5. **Keep it updated** — weeklyfor in-progress items

---

## 📞 Common Questions

### Q: Which rules apply to my work?

**A:** Check by category:
- **Administrative** [A1-A6] → Team/project level
- **Technical** [T1-T15] → Design/implementation
- **Inspections** [IN1-IN12] → Testing/validation
- **Events** [S1-S4], [D1-D9] → Competition participation

Then read the rule in RULES.md to see if it applies to your specific task.

### Q: How do I show that a rule is met?

**A:** Use the **Evidence Linking** approach:
1. Implement the requirement in code/design
2. Write tests that verify it
3. Document in your technical doc
4. Link from COMPLIANCE_CHECKLIST.md to evidence

Example:
```
Rule: [T14.3.5] RES bypass relay must be mandatory
Evidence: handler.py line 42-48, test_safety.py::test_res_bypass_mandatory
```

### Q: What if a rule doesn't apply to my work?

**A:** Mark it as `✗` (Not Applicable) in COMPLIANCE_CHECKLIST.md with a note.

Example:
```
| T2.6.4 | Wheel/brake distance | ✗ | N/A | - | - | Software-only, not applicable |
```

### Q: A rule seems to conflict with another. What do I do?

**A:** Document in COMPLIANCE_CHECKLIST.md under "Blocking Issues" and escalate to Technical Lead.

### Q: When should I update COMPLIANCE_CHECKLIST.md?

**A:** 
- **Weekly:** Review in-progress items
- **After completing work:** Mark rules ✓ and link evidence
- **Monthly:** Overall review and status update
- **When dependencies change:** Adjust due dates

---

## 🔗 Document Links Quick Reference

### Core Framework
- [RULES.md](./RULES.md) — Complete rule definitions
- [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) — Fulfillment status
- [CLAUDE.md](./CLAUDE.md) — Project integration guidelines

### Templates
- [TECHNICAL_DOCUMENTATION.md](.templates/TECHNICAL_DOCUMENTATION.md)
- [COMPLIANCE_TEMPLATE.md](.templates/COMPLIANCE_TEMPLATE.md)

### Project Docs
- [README.md](./README.md) — Technical overview
- [.github/workflows/](./.github/workflows/) — CI/CD pipelines

---

## 📊 At a Glance

### Rules by Implementation Status

```
✓ Complete (13 rules)
├─ Software safety protocols [T14.3.5], [T14.5.4], [T14.8.1], [T14.8.2]
├─ RunPod compliance [EV4.7.3], [EV5.8.8]
└─ Admin assumptions [A1.2.1], [A2.1.3], [A2.1.1]

◐ In Progress (8 rules)
├─ Team documentation [A3], [A4]
├─ Sustainability tracking [S3.5.14], [S3.7]
└─ Event procedures [D7.1.1], [D7.8]

○ Not Started (20 rules)
├─ Team processes [A5], [A6]
├─ Event logistics [S1-S4], [D1-D9]
└─ Inspection readiness [IN1-IN12]

✗ Not Applicable (10 rules)
└─ Physical vehicle requirements [T2-T6], [IN5-IN8]
```

---

## 🚀 Getting Started

**First Time?**

1. Read [CLAUDE.md](./CLAUDE.md) (15 min)
2. Skim [RULES.md](./RULES.md) sections relevant to you (30 min)
3. Check [COMPLIANCE_CHECKLIST.md](./COMPLIANCE_CHECKLIST.md) for your area (10 min)
4. Copy template from `.templates/` for your work (5 min)
5. Add rule references to your documentation (ongoing)

**Quick Compliance Check:**

```bash
# See compliance status
cat COMPLIANCE_CHECKLIST.md | head -50

# Find your rule
grep "\[T14.3.5\]" RULES.md

# Find related work
grep -r "\[T14.3.5\]" .
```

---

## 📅 Review Schedule

| Item | Frequency | Owner | Due |
|------|-----------|-------|-----|
| COMPLIANCE_CHECKLIST.md status | Weekly | Tech Lead | Every Monday |
| Rule completion review | Bi-weekly | Project Lead | 2nd Wednesday |
| Master framework update | Monthly | Doc Lead | Last Friday |
| Full compliance audit | Quarterly | Project Manager | End of quarter |

---

**Last Updated:** 2026-04-27  
**Framework Version:** 1.0  
**Based On:** Formula Student Rules 2025 v1.1

---

## Shortcut Links

Jump to sections:
- [Rules by Category](#rule-categories-from-rulesmd)
- [Rules by Topic](#rules-by-topic)
- [Compliance Status](#compliance-tracking)
- [How to Integrate](#-how-to-integrate-rules-into-your-work)
- [FAQ](#-common-questions)

---

**Need help?** → Check [CLAUDE.md](./CLAUDE.md) section "Questions & Escalation"
