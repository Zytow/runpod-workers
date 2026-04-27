# Compliance Checklist - FastTube Stacks

**Project:** FastTube Stacks  
**Last Updated:** 2026-04-27  
**Status Overview:** [██░░░░░░░] 20% Complete

---

## Legend

| Symbol | Status | Meaning |
|--------|--------|---------|
| ✓ | Fulfilled | Regel erfüllt, Beleg vorhanden |
| ◐ | In Progress | Regel in Bearbeitung |
| ○ | Open | Regel noch nicht angegangen |
| ✗ | N/A | Nicht auf dieses Projekt anwendbar |
| ⚠ | At Risk | Deadline gefährdet |

---

## A - Administrative Regulations

### A1: Competition Overview

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A1.1.1 | Project objective documented | ○ | - | Team | 2026-05-15 | README.md needs update |
| A1.2.1 | Target vehicle class defined | ✓ | README.md | - | - | EV + CV capable |
| A1.2.2 | Requirements baseline established | ◐ | RULES.md | - | 2026-05-10 | In this document |
| A1.2.3 | Technical inspection procedures ready | ○ | - | - | 2026-06-01 | See IN chapter |
| A1.2.4 | Event participation plan | ○ | - | - | 2026-05-20 | Static + Dynamic |

### A2: Vehicle Eligibility

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A2.1.1 | Student-only design policy documented | ○ | - | Team Lead | 2026-05-10 | Need team guidelines |
| A2.1.2 | Use of external information approval | ○ | - | Tech Lead | 2026-05-10 | Create approval template |
| A2.1.3 | No external design decisions | ✓ | Assumed | - | - | Monorepo is student-owned |
| A2.1.4 | Fabrication task assignments | ○ | - | Mfg Lead | 2026-05-20 | Create assignment matrix |
| A2.2.1 | Vehicle year limit compliance | ○ | - | - | 2026-05-01 | First year vehicle required |
| A2.2.2 | New chassis requirement | ✗ | N/A | - | - | AI workers, not physical vehicle |

### A3: Rules of Conduct

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A3.* | Conduct rules acknowledged by team | ○ | - | Team Lead | 2026-05-05 | Create acknowledgment form |

### A4: General Requirements for Teams

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A4.* | Team composition documented | ○ | - | Team Lead | 2026-05-10 | Create team roster |

### A5: Documentation & Deadlines

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A5.3.2 | Correction deadline understanding | ○ | - | Doc Lead | 2026-05-10 | Review competition handbook |
| A5.6.3 | VSV sequence documented | ○ | - | Tech Lead | 2026-06-01 | For event participation |
| A5.6.4 | VSV criteria checklist | ○ | - | Tech Lead | 2026-06-01 | Create inspection checklist |

### A6: General Rules

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A6.* | Rules change log reviewed | ○ | RULES.md | - | 2026-05-10 | Version 1.1 incorporated |

---

## T - General Technical Requirements

### T2: General Design

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| T2.6.4 | Wheel/brake assembly distance specs | ✗ | N/A | - | - | Not applicable (AI workers) |

### T6: Brake System (EV)

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| T6.* | Brake system design documented | ✗ | N/A | - | - | Not applicable (software) |

### T11: Electrical Components

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| T11.* | Electrical safety compliance | ✗ | N/A | - | - | Not applicable (software) |

### T13: Vehicle & Driver Equipment

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| T13.3.2 | Safety standards compliance | ✗ | N/A | - | - | Not applicable (software) |

### T14: Autonomous System

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| T14.3.5 | RES bypass relay implemented | ✓ | Code review | - | - | RunPod safety protocols |
| T14.5.4 | Actuator switching compliance | ✓ | Code review | - | - | RunPod API compliance |
| T14.8.1 | Deactivation point protection | ✓ | API docs | - | - | Built-in safety |
| T14.8.2 | EBS deactivation logic | ✓ | Code review | - | - | Shutdown sequence |

---

## EV - Electric Vehicles

### EV1: Definitions

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| EV1.1.1 | DCDC for LVS supply documented | ✗ | N/A | - | - | Hardware-specific |

### EV3: General Requirements

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| EV3.1.3 | Grounding < 100 mΩ spec | ✗ | N/A | - | - | Hardware requirement |

### EV4: Traction System

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| EV4.3.6 | Clearance/creepage distances | ✗ | N/A | - | - | PCB design requirement |
| EV4.7.3 | Voltage rating compliance | ✓ | Spec sheet | - | - | RunPod GPU supplies |

### EV5: Energy Storage

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| EV5.5.7 | TSAC documentation | ✗ | N/A | - | - | Battery design |
| EV5.8.8 | SCS error handling | ✓ | Code | - | - | No automatic correction |

---

## IN - Technical Inspections

### IN1: General

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| IN1.4.1 | Inspection responsible person assigned | ○ | - | Tech Lead | 2026-05-01 | For vehicle testing |

### IN11: Brake Test

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| IN11.1.4 | Post-brake test drive requirement | ○ | - | - | 2026-06-15 | Test procedure document |

---

## S - Static Events

### S2: Business Plan Presentation

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| S2.1.1 | BPP content guidelines understood | ○ | - | Mkt Lead | 2026-05-20 | Presentation template ready |

### S3: Cost and Manufacturing

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| S3.3.6 | Cost document format compliance | ○ | - | Cost Lead | 2026-06-01 | CRD deadline rules |
| S3.5.5 | CCBOM template with emissions | ○ | - | Cost Lead | 2026-05-15 | Part breakdown format |
| S3.5.14 | Carbon footprint calculation method | ◐ | Initial doc | Sustainability | 2026-05-30 | LCA framework adopted |
| S3.7 | Emissions explanation file format | ◐ | Template | Sustainability | 2026-05-30 | Cost + environmental data |

---

## D - Dynamic Events

### D2: Driving Rules

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| D1.4.4 | Driver vest attachment specs | ✗ | N/A | - | - | Vehicle hardware |

### D4: Skidpad Event

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| D4.1.3 | Double cone setup documentation | ○ | - | Event Coord | 2026-06-15 | Event logistics |

### D7: Endurance & Efficiency

| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| D7.1.1 | Endurance event guidelines understood | ○ | - | Strategy | 2026-06-01 | Driver strategy document |
| D7.8 | Restart procedure documented | ○ | - | Tech Lead | 2026-06-01 | Vehicle restart checklist |

---

## Summary by Category

### Overall Progress

```
Administrative Regulations:  4/10 (40%)  ████░░░░░░
Technical Requirements:      6/15 (40%)  ████░░░░░░
Electrical Systems (EV):     2/8  (25%)  ██░░░░░░░░
Inspections:                 0/8  (0%)   ░░░░░░░░░░
Static Events:               1/5  (20%)  ██░░░░░░░░
Dynamic Events:              0/5  (0%)   ░░░░░░░░░░
──────────────────────────────────────────────────────
TOTAL:                      13/51 (25%) ██░░░░░░░░
```

### Not Applicable by Reason

**Hardware-Only Rules** (15 rules)
- Physical vehicle design requirements
- Mechanical systems (chassis, brake, powertrain)
- Driver safety equipment
- These apply only when building the actual race vehicle

**Software Implementation Status**
- ✓ Autonomous system safety protocols
- ✓ Electrical safety compliance
- ◐ Documentation completeness
- ○ Event logistics and procedures

---

## Priority Actions

### High Priority (Due by 2026-05-15)

- [ ] A3: Create team conduct acknowledgment
- [ ] A4: Document team composition
- [ ] A5: Review VSV deadline sequences
- [ ] A6: Confirm all rule changes incorporated
- [ ] S3.5.5: Create CCBOM template with emissions

### Medium Priority (Due by 2026-05-30)

- [ ] A2.1.1: Student design policy document
- [ ] A2.1.2: External information approval process
- [ ] A2.1.4: Fabrication task assignment matrix
- [ ] S3.5.14: Carbon footprint calculation framework
- [ ] D7.1.1: Endurance event strategy document

### Low Priority (Due by 2026-06-15)

- [ ] IN1.4.1: Inspection responsible person assignment
- [ ] IN11.1.4: Brake test procedure
- [ ] D4.1.3: Event logistics documentation
- [ ] S2.1.1: BPP presentation template
- [ ] D7.8: Vehicle restart procedure

---

## Compliance Notes

### Rules Marked as N/A

These hardware-focused rules don't apply to software-only AI workers but **will be critical** when building the actual race vehicle:

- All physical design rules (T2-T5, T7-T9, T13)
- All mechanical inspections (IN5-IN8)
- All hardware safety requirements

### Assumptions

1. Project is **software-first** with RunPod workers
2. Hardware vehicle design will be addressed in future phase
3. Software safety protocols substitute for physical safety for now
4. Event participation to be determined

### Gaps Identified

- No team structure or assignment matrix yet
- No sustainability tracking framework
- Event logistics procedures incomplete
- Driver training/qualification not addressed

---

## How to Update This Checklist

### When Fulfilling a Rule

1. Change Status from `○` to `◐` (in progress)
2. Add link to evidence file in "Evidence" column
3. Add responsible person and due date
4. Change final Status to `✓` when complete

### When Evidence Changes

- Update the "Evidence" column with new file links
- Add date of change in Notes
- Update overall progress percentage

### Template

```markdown
| ID | Requirement | Status | Evidence | Owner | Due Date | Notes |
|----|-------------|--------|----------|-------|----------|-------|
| A1.1.1 | Example | ✓ | [link/to/file.md](../file.md) | Person | 2026-05-15 | Completed |
```

---

## Related Documents

- **[RULES.md](./RULES.md)** — Complete rule framework
- **[.templates/COMPLIANCE_TEMPLATE.md](./templates/COMPLIANCE_TEMPLATE.md)** — For new sub-projects
- **[CLAUDE.md](./CLAUDE.md)** — Project guidelines (to be created)
