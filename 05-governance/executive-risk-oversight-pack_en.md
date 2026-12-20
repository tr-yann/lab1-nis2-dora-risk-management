[Version française](executive-risk-oversight-pack_fr.md)

# Executive Cyber Risk Oversight Pack

## Purpose and status

This document provides an illustrative management-level risk oversight model for the fictional financial entity used in this lab. It is a portfolio demonstration, not a client deliverable, legal opinion, regulatory assessment or statement of compliance.

The pack is designed to help a CISO, CIO, risk owner and governing body move from a technical risk register to accountable management decisions.

## 1. Governance principles

1. The governing body sets direction, approves the risk appetite and oversees material exposure.
2. Executive management translates that direction into policy, resources and operating priorities.
3. The CISO coordinates information security risk management and provides an independent view of security exposure where the reporting structure permits.
4. The CIO or IT Director owns the delivery and resilience of the information systems within the authority delegated to that role.
5. Business and service owners remain accountable for risks arising from the services and processes they own.
6. Risk acceptance must be made by an authorised risk owner within documented delegation and appetite. A security function may advise but should not accept business risk on behalf of another owner.

## 2. Illustrative risk appetite statements

The following statements are scenario assumptions. They are not universal thresholds and must be approved, calibrated and reviewed by the organisation.

| Risk domain | Illustrative appetite | Management response |
| --- | --- | --- |
| Confidentiality of client information | Very low appetite for unauthorised disclosure | Escalate material exposure and require documented treatment |
| Availability of critical services | Low appetite for disruption beyond approved service tolerances | Invoke continuity arrangements and escalate tolerance breaches |
| Regulatory reporting | Very low appetite for missed applicable deadlines | Maintain obligation ownership, decision logs and tested escalation |
| Third-party concentration | Limited appetite where critical services lack viable alternatives | Review exit plans, substitutability and concentration exposure |
| Privileged access | Very low appetite for unmanaged or unreviewed privileged access | Require time-bound access, monitoring and periodic recertification |

## 3. Risk and control traceability

Each material risk should be traceable through the following chain:

Business objective -> risk scenario -> accountable risk owner -> control objective -> control activity -> evidence -> test procedure -> result -> finding -> corrective action -> verified closure.

A framework mapping is a reference aid. It does not by itself prove that a control is implemented or effective.

## 4. Illustrative escalation model

| Condition | Initial action | Escalation |
| --- | --- | --- |
| Risk remains within approved appetite and controls operate as designed | Monitor and retain evidence | Routine management reporting |
| KRI reaches an early warning threshold | Validate data and investigate trend | Control owner and risk owner |
| Tolerance is breached or a material control fails | Contain exposure and agree an action plan | CISO, CIO, business owner and relevant executive |
| Critical service or regulatory obligation may be materially affected | Activate incident or continuity governance as applicable | Executive management and governing body under the incident protocol |
| Residual risk exceeds delegated authority | Do not accept locally | Refer to the authorised higher-level risk authority |

A KRI is an indicator. A threshold is a defined point for review or action. A trigger is an event or condition that initiates a response. These terms should not be used interchangeably.

## 5. Monthly executive reporting template

### Overall position
- Reporting period:
- Prepared by:
- Scope and material changes:
- Overall status and rationale:
- Decisions requested:

### Top risks
| Risk ID | Scenario | Inherent exposure | Residual exposure | Appetite position | Owner | Trend | Decision or action |
| --- | --- | --- | --- | --- | --- | --- | --- |

### Control assurance
| Control ID | Objective | Owner | Evidence period | Design result | Operating result | Exceptions | Next review |
| --- | --- | --- | --- | --- | --- | --- | --- |

### Remediation
| Finding | Root cause | Action owner | Due date | Dependency | Status | Closure evidence |
| --- | --- | --- | --- | --- | --- | --- |

### Decisions and escalations
Record the decision, decision authority, date, rationale, conditions, review date and any dissenting view. Link the decision to the relevant risk record.

## 6. Risk acceptance record

A complete acceptance record should include:
- Risk identifier and scenario.
- Business impact and affected services.
- Existing controls and their evidence status.
- Residual risk assessment and uncertainty.
- Available treatment options and estimated effort.
- Reason for acceptance.
- Named risk owner and evidence of delegated authority.
- Expiry or review date.
- Trigger conditions requiring earlier reconsideration.

Acceptance is not permanent closure. It remains subject to monitoring and review.

## 7. CISO and CIO working relationship

The CISO provides security policy, risk insight, assurance and challenge. The CIO or IT Director is responsible for information systems delivery, service performance, architecture and operational capacity within the organisation's delegation model. The two roles must coordinate on priorities, investment, technical debt, service resilience and remediation.

Where the organisation combines these responsibilities in one person, the governance model should identify how conflicts of interest and independent challenge are handled.

## 8. Assurance limitations

- All thresholds and reporting examples in this document are illustrative.
- Regulatory applicability must be assessed for each entity, service and jurisdiction.
- Framework references do not establish compliance.
- Risk scores are decision aids, not objective measurements of loss.
- Management reporting should distinguish verified evidence from estimates, assumptions and management judgement.
- No real client, organisation or production environment is represented.

## 9. Review checklist

- [ ] Risk appetite approved by the appropriate authority.
- [ ] Risk owners and control owners are named.
- [ ] Material risks are linked to business objectives and services.
- [ ] KRIs have definitions, sources, owners and review frequency.
- [ ] Thresholds and escalation paths are approved.
- [ ] Risk acceptances have delegated authority and review dates.
- [ ] Control tests retain reproducible evidence.
- [ ] Executive decisions are recorded and tracked.
