# Pay-What-You-Can (Soul Kitchen OS)

> *"Everyone deserves a seat at the table. And I mean the same table."*

**Pay-What-You-Can** is an open-source operational blueprint and Python coordinator for dignity-driven community restaurants inspired by JBJ Soul Kitchen. Everyone shares the same dining room, real plates, and cloth napkins—with **zero visible labels**, a **pay-what-you-can or 30-minute volunteer** model, structured **HoReCa reskilling**, and **progressive staff recruitment from volunteers**.

---

## Quick Start

```text
Pay-What-You-Can/
├── README.md
├── LICENSE
└── Pay-What-You-Can.py

What Pay-What-You-Can.py HandlesVolunteer progression: Orientation → Dish & Prep → Dining Support → Line Apprentice → Shift Mentor (with hygiene/HACCP gating).Shift distribution: Balances roles, capacities, and prerequisites.Anonymous settlement: Separates internal community_pool accounting from the guest receipt (Minimum: 0. Suggested donation.).HoReCa export: Generates a summary ledger for partner references.Core PrinciplesZero visible stigma: Same menu, same service, no separate queues.Dignified contribution: Cash donation above/below suggested cost or 30 minutes of volunteering.Volunteer-to-staff pipeline: Permanent roles are filled progressively from certified, reliable volunteers.Open-source replication: Free to fork, adapt, and deploy.European PCM Project Framework (12 Months)1. StakeholdersStakeholderInterest / RoleInfluence / ImpactEngagement StrategyDirect guestsDignified meals, social inclusion, trainingLow / HighAnonymous receipts, equal serviceVolunteers (future staff)Experience, reskilling, paid transitionMedium / High5-stage track, HACCP certificationPaying guests & donorsQuality dining, community impactHigh / MediumTransparent anonymized pool reportsLocal HoReCa employersHiring pipeline, CSRMedium / HighPlacement partnerships at 60h+Local authorities (City Hall, DAS, AJOFM)Inclusion & employmentHigh / MediumMoUs and referral pathwaysDSVSA / DSPFood safety & hygiene complianceHigh / HighPreventive audits, mandatory HACCPLocal markets & suppliersFood surplus reductionMedium / MediumSurplus & discount agreements2. ObjectivesGeneral Objective: Reduce food insecurity and social exclusion through a replicable dignity-first dining model.Specific Objectives:Serve 150 meals/day by Month 12 with zero visible labels.Recruit ≥ 80% of operational staff progressively from trained volunteers.Train 60 volunteers/year on the HoReCa track (target 40% placement).Maintain open-source documentation and anonymized financial reporting.3. Logical Framework (Logframe)Intervention LogicObjectively Verifiable IndicatorsSources of VerificationKey AssumptionsImpact: Higher dignity & inclusion>90% equal-treatment rating; +25% reintegrationAnonymous surveys, partner statsCommunity supports social diningOutcome: Self-reinforcing kitchen & pipeline150 meals/day; 5–8 internal hiresLedger exports, contractsSteady donor/guest mixOutput 1: Authorized 40-seat venueDSVSA/DSP approval by Month 3Permits, inspection logsSocial lease or municipal spaceOutput 2: Open-source shift & pool enginePublic repo; 100% anonymized logsGitHub, CSV/JSON exportsSimple volunteer adoptionOutput 3: Certified volunteer workforce60 HACCP trainings; 30 at 60h+Certificates, mentor logsRetention across stagesOutput 4: Mixed financial sustainabilityPool covers ≥ 85% of zero-bill meals by M12Monthly pool balance sheetActive surplus agreements4. DiagramsSWOTStrengthsWeaknesses• Zero visible stigma• Lower food/labor costs via surplus & shifts• Internal hiring boosts retention• Early volunteer turnover• Reliance on initial mentor core• Variable donation cashflowOpportunitiesThreats• HoReCa labor shortages• EU/CSR social economy grants• Easy multi-city replication• Permitting delays• Energy/food price spikes• Volunteer burnout without rotationGantt Chart (Months 1–12)PlaintextActivity                          | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10| M11| M12|
----------------------------------|----|----|----|----|----|----|----|----|----|----|----|----|
A1. Legal, MoUs & venue sourcing  |████|████|    |    |    |    |    |    |    |    |    |    |
A2. Fit-out & DSVSA/DSP licensing |    |████|████|    |    |    |    |    |    |    |    |    |
A3. Python OS setup & testing     |████|████|████|    |    |    |    |    |    |    |    |    |
A4. Cohort 1 HACCP & onboarding   |    |    |████|████|    |    |    |    |    |    |    |    |
A5. Daily service operations        |    |    |    |████|████|████|████|████|████|████|████|████|
A6. HoReCa reskilling & shifts    |    |    |    |    |████|████|████|████|████|████|████|████|
A7. Internal hiring from cohorts  |    |    |    |    |    |████|    |    |████|    |    |████|
A8. Audits, public report & GitHub|    |    |    |    |    |████|    |    |    |    |    |████|
Ishikawa (Fishbone) — Service Bottleneck / Loss of DignityPlaintext[PEOPLE]                                 [PROCESSES]
  ├─ Early volunteer churn                 ├─ Unclear 30-min task cards
  ├─ Missing HACCP onboarding              ├─ Weak peak-hour rotation
  └─ Lead coordinator fatigue               └─ Single-station overload
              \                                       /
               ▼                                     ▼
        ──────────────────────────────────────────────────► [SERVICE DISRUPTION]
               ▲                                     ▲
              /                                       \
[MATERIALS]                              [ENVIRONMENT]
  ├─ Unpredictable surplus                 ├─ Donation dips
  ├─ Worn tableware                        ├─ Licensing delays
  └─ Equipment downtime                    └─ Accidental labeling
Risk TreePlaintext                     [CRITICAL RISK: Service Suspension]
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        ▼                           ▼                           ▼
   [Financial]                 [Hygiene/Ops]                [Staffing]
  Pool < 50% coverage         Food safety/audit fail       Shift shortages
  -> 2-mo reserve +           -> Strict HACCP gate         -> Auto-rotation +
     market surplus                before kitchen access      paid promotions
5. Progressive Staffing (From Volunteers)RoleRecruitment PathCore DutyPromotion GateCoordinator / AdminFounder / part-timePartnerships, reporting, poolOps lead + 3 mo activeHead Chef / MentorInitial hire (or veteran vol.)Menus, HACCP, coachingCulinary cert + mentoringPrep / Line Cooks (2)From volunteersPrep, hot line, standards60h + HACCP certDining Room Lead (1)From volunteersHospitality, 30-min onboarding40h + team reviewDish & Reset Lead (1)From volunteersWarewashing flow, hygiene20h + consistency6. Indicative 12-Month Budget (EUR)Budget LineScopeAmount (EUR)ShareFit-out, tableware & permitsKitchen gear, real plates/linen, DSVSA/DSP18,00020.0%Progressive payrollChef (12m) + volunteer-promoted roles (from M6)34,00037.8%Training & certificationsHACCP/SSM courses, PPE for 60 volunteers6,0006.7%Food (net of surplus)Staples & top-ups for 150 meals/day20,00022.2%Utilities & social rentWater, gas, power, cleaning, space8,5009.4%Open-source ops & printHosting, docs, community cards1,5001.7%Contingency reserveBuffer for price/repair shocks2,0002.2%Total90,000100%7. Activity ListA1–A2: Legal setup, MoUs, venue fit-out, DSVSA/DSP & fire approvals.A3: Configure Pay-What-You-Can.py for shifts, progression, and pool accounting.A4: Recruit and certify the first volunteer cohort.A5–A6: Run daily service and structured HoReCa training stages.A7: Open paid roles internally at Months 6, 9, and 12.A8: Publish anonymized impact/financial reports and release updates on GitHub.



----


Activity                          | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10| M11| M12|
----------------------------------|----|----|----|----|----|----|----|----|----|----|----|----|
A1. Legal, MoUs & venue sourcing  |████|████|    |    |    |    |    |    |    |    |    |    |
A2. Fit-out & DSVSA/DSP licensing |    |████|████|    |    |    |    |    |    |    |    |    |
A3. Python OS setup & testing     |████|████|████|    |    |    |    |    |    |    |    |    |
A4. Cohort 1 HACCP & onboarding   |    |    |████|████|    |    |    |    |    |    |    |    |
A5. Daily service operations        |    |    |    |████|████|████|████|████|████|████|████|████|
A6. HoReCa reskilling & shifts    |    |    |    |    |████|████|████|████|████|████|████|████|
A7. Internal hiring from cohorts  |    |    |    |    |    |████|    |    |████|    |    |████|
A8. Audits, public report & GitHub|    |    |    |    |    |████|    |    |    |    |    |████|



----



[PEOPLE]                                 [PROCESSES]
  ├─ Early volunteer churn                 ├─ Unclear 30-min task cards
  ├─ Missing HACCP onboarding              ├─ Weak peak-hour rotation
  └─ Lead coordinator fatigue               └─ Single-station overload
              \                                       /
               ▼                                     ▼
        ──────────────────────────────────────────────────► [SERVICE DISRUPTION]
               ▲                                     ▲
              /                                       \
[MATERIALS]                              [ENVIRONMENT]
  ├─ Unpredictable surplus                 ├─ Donation dips
  ├─ Worn tableware                        ├─ Licensing delays
  └─ Equipment downtime                    └─ Accidental labeling


[CRITICAL RISK: Service Suspension]
                                    │
        ┌───────────────────────────┼───────────────────────────┐
        ▼                           ▼                           ▼
   [Financial]                 [Hygiene/Ops]                [Staffing]
  Pool < 50% coverage         Food safety/audit fail       Shift shortages
  -> 2-mo reserve +           -> Strict HACCP gate         -> Auto-rotation +
     market surplus                before kitchen access      paid promotions



     
  
