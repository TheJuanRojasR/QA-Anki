# QA-Anki — English Edition

**256 concepts · 512 flashcards · 15 modules**

A study deck for English-speaking learners who are new to software testing. Adapted from the Spanish QA deck, retaining all 196 original concepts, 60 extensions, concept IDs, order, and learning priorities. The explanations are original study wording, not verbatim official ISTQB definitions. Examples and scenarios are illustrative, not reports of real incidents.

## How to study

- Card A — explain the term in your own words. Use the core concept as the main answer. The example, technical definition, and takeaway reinforce it.
- Card B — identify the term from a practical scenario; use the explanation to check your reasoning. Accept established synonyms where appropriate.
- Begin with P1 concepts. Ten new cards per day is a starting point, not a requirement. Adjust according to review workload.
- Recall the answer before revealing it. Do not memorize every sentence on the back.

### Learning priorities

| Priority | Purpose | Concepts | Cards |
|---|---|---:|---:|
| P1 | Core QA foundations, design and management | 116 | 232 |
| P2 | Supporting professional and technical knowledge | 107 | 214 |
| P3 | Specialized tools and deeper topics | 33 | 66 |

## Module index

| Module | Concepts | IDs |
|---|---:|---|
| QA Fundamentals | 14 | QA-001–QA-014 |
| Test Artifacts | 19 | QA-015–QA-033 |
| Test Levels and Scope | 12 | QA-034–QA-045 |
| Test Types and Approaches | 20 | QA-046–QA-065 |
| Test Design and Coverage | 22 | QA-066–QA-087 |
| Agile and Processes | 28 | QA-088–QA-115 |
| Test Automation | 25 | QA-116–QA-140 |
| Test-Driven Practices and Doubles | 7 | QA-141–QA-147 |
| API Testing and Architecture | 17 | QA-148–QA-164 |
| Version Control and Operations | 30 | QA-165–QA-194 |
| Testing Activities | 2 | QA-195–QA-196 |
| Extension A — QA Fundamentals and Principles | 12 | QA-197–QA-208 |
| Extension B — Test Management and Reviews | 23 | QA-209–QA-231 |
| Extension C — API and Automation Essentials | 17 | QA-232–QA-248 |
| Extension D — Practical QA | 8 | QA-249–QA-256 |

## Terminology and implementation notes

- Defect, bug and fault can be synonyms; error refers to a human mistake and failure to observed incorrect behavior. Unit/component testing and retesting/confirmation testing are also overlapping terms. The application prompts specify the vocabulary context when appropriate.
- Smoke and sanity testing are team conventions. End-to-end describes scope, not an additional formal ISTQB test level.
- Scrum conventions such as story points, user stories and Definition of Ready are not mandatory Scrum elements. Test double naming varies by framework.
- Technical definitions are study paraphrases from the prior deck, with selected clarity edits, not a new line-by-line official glossary verification.
- Core Concept is the plain-language answer. Technical Definition adds professional terminology. Key Takeaway is a useful contrast, limit, or practical reminder. Audio is optional and is not included.
- The source IDs identify the same concepts as the Spanish deck. Use a separate English Anki note type/deck and distinct generated note GUIDs to avoid overwriting Spanish notes.

## Complete flashcards

## QA Fundamentals

### 001. Flaky Test

**Origin:** Original list · **Priority:** P2 · **Module:** QA Fundamentals

#### QA-001-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Flaky Test  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Flaky Test

**CORE CONCEPT**
A test that sometimes passes and sometimes fails without a relevant change in the software or test conditions.

**PRACTICAL EXAMPLE**
A UI check fails intermittently because it clicks before a dialog appears.

**TECHNICAL DEFINITION**
A test with inconsistent outcomes under equivalent conditions.

**KEY TAKEAWAY**
Investigate nondeterminism instead of accepting a passing rerun as a fix.

#### QA-001-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What kind of test is this?

**PRACTICAL SCENARIO**
On the same build and data, an automated check passes three times and fails twice due to timing.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Flaky Test

**CORE CONCEPT**
A test that sometimes passes and sometimes fails without a relevant change in the software or test conditions.

**WHY THIS IS CORRECT**
The outcome changes under equivalent conditions, making the check unreliable.

**TECHNICAL DEFINITION**
A test with inconsistent outcomes under equivalent conditions.

**KEY TAKEAWAY**
Investigate nondeterminism instead of accepting a passing rerun as a fix.

---

### 002. Edge Case

**Origin:** Original list · **Priority:** P2 · **Module:** QA Fundamentals

#### QA-002-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Edge Case  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Edge Case

**CORE CONCEPT**
An unusual situation at the limits of normal use.

**PRACTICAL EXAMPLE**
Upload a file at the maximum supported size.

**TECHNICAL DEFINITION**
A scenario involving extreme or unusual operating conditions.

**KEY TAKEAWAY**
An extreme case is a scenario; boundary value analysis is a technique.

#### QA-002-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What kind of case is this, rather than the design technique?

**PRACTICAL SCENARIO**
A username field accepts up to 100 characters. A tester chooses exactly 100 as an unusual extreme.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Edge Case

**CORE CONCEPT**
An unusual situation at the limits of normal use.

**WHY THIS IS CORRECT**
The input is at an extreme of the supported range.

**TECHNICAL DEFINITION**
A scenario involving extreme or unusual operating conditions.

**KEY TAKEAWAY**
An extreme case is a scenario; boundary value analysis is a technique.

---

### 003. QA

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-003-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY DISCIPLINE  
**Term:** QA  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** QA

**CORE CONCEPT**
Quality assurance (QA) improves processes and builds confidence that quality requirements will be met.

**PRACTICAL EXAMPLE**
Introduce peer reviews of requirements to prevent misunderstandings.

**TECHNICAL DEFINITION**
Process-oriented activities that provide confidence in meeting quality requirements.

**KEY TAKEAWAY**
Quality assurance is process-oriented; testing contributes to quality but is not all of QA.

#### QA-003-B · Practical application

**FRONT**

**Header:** Software Testing  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which quality discipline is this?

**PRACTICAL SCENARIO**
A company standardizes development practices and reviews its process to prevent defects.

**Instruction:** Identify the correct term.

**BACK**

**Term:** QA

**CORE CONCEPT**
Quality assurance (QA) improves processes and builds confidence that quality requirements will be met.

**WHY THIS IS CORRECT**
The focus is improving processes rather than inspecting finished products.

**TECHNICAL DEFINITION**
Process-oriented activities that provide confidence in meeting quality requirements.

**KEY TAKEAWAY**
Quality assurance is process-oriented; testing contributes to quality but is not all of QA.

---

### 004. QC

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-004-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY DISCIPLINE  
**Term:** QC  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** QC

**CORE CONCEPT**
Quality control (QC) evaluates products or work results to check whether they meet quality requirements.

**PRACTICAL EXAMPLE**
Inspect a finished release against its agreed requirements.

**TECHNICAL DEFINITION**
Product-oriented activities used to evaluate conformity to quality requirements.

**KEY TAKEAWAY**
Quality control is product-oriented; QA emphasizes processes.

#### QA-004-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which quality discipline focuses on evaluating the product?

**PRACTICAL SCENARIO**
A team examines a completed build and records deviations from specifications.

**Instruction:** Identify the correct term.

**BACK**

**Term:** QC

**CORE CONCEPT**
Quality control (QC) evaluates products or work results to check whether they meet quality requirements.

**WHY THIS IS CORRECT**
The team is checking the output for conformance.

**TECHNICAL DEFINITION**
Product-oriented activities used to evaluate conformity to quality requirements.

**KEY TAKEAWAY**
Quality control is product-oriented; QA emphasizes processes.

---

### 005. Software Quality

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-005-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Software Quality  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Software Quality

**CORE CONCEPT**
How well software meets requirements and user needs.

**PRACTICAL EXAMPLE**
A banking app is accurate, secure, accessible, and reliable.

**TECHNICAL DEFINITION**
The degree to which software satisfies specified requirements and relevant stakeholder quality needs.

**KEY TAKEAWAY**
Passing functional tests does not guarantee a high-quality product.

#### QA-005-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What overall property is inadequate?

**PRACTICAL SCENARIO**
A feature meets its functional requirements but is too slow for customers.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Software Quality

**CORE CONCEPT**
How well software meets requirements and user needs.

**WHY THIS IS CORRECT**
Quality includes user needs and relevant quality characteristics, not just functionality.

**TECHNICAL DEFINITION**
The degree to which software satisfies specified requirements and relevant stakeholder quality needs.

**KEY TAKEAWAY**
Passing functional tests does not guarantee a high-quality product.

---

### 006. Testing

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-006-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Testing  
**Question:** What is Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Testing

**CORE CONCEPT**
Checking software or related work to learn about its quality.

**PRACTICAL EXAMPLE**
Review a requirement and run checks on its implementation.

**TECHNICAL DEFINITION**
Activities that evaluate test objects and provide information about quality and defects.

**KEY TAKEAWAY**
Testing evaluates; debugging finds and corrects causes of defects.

#### QA-006-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What activity is this?

**PRACTICAL SCENARIO**
A team examines a specification, executes the application, and reports evidence about risks and behavior.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Testing

**CORE CONCEPT**
Checking software or related work to learn about its quality.

**WHY THIS IS CORRECT**
Both static and dynamic evaluation contribute information about quality.

**TECHNICAL DEFINITION**
Activities that evaluate test objects and provide information about quality and defects.

**KEY TAKEAWAY**
Testing evaluates; debugging finds and corrects causes of defects.

---

### 007. Defect

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-007-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Defect  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Defect

**CORE CONCEPT**
A flaw in a work product, such as a requirement, design, or code, that may cause incorrect behavior.

**PRACTICAL EXAMPLE**
A tax calculation uses the wrong rate in its code.

**TECHNICAL DEFINITION**
An imperfection in a work product that may cause incorrect behavior.

**KEY TAKEAWAY**
A defect can exist without causing a visible failure.

#### QA-007-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which formal term names the imperfection?

**PRACTICAL SCENARIO**
A formal QA report describes an incorrect formula in the implementation, even before anyone runs it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Defect

**CORE CONCEPT**
A flaw in a work product, such as a requirement, design, or code, that may cause incorrect behavior.

**WHY THIS IS CORRECT**
The formula is a flaw in a work product, not an observed failure.

**TECHNICAL DEFINITION**
An imperfection in a work product that may cause incorrect behavior.

**KEY TAKEAWAY**
A defect can exist without causing a visible failure.

---

### 008. Bug

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-008-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Bug  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Bug

**CORE CONCEPT**
An informal name for a software defect.

**PRACTICAL EXAMPLE**
Report that clicking Save unexpectedly clears the form.

**TECHNICAL DEFINITION**
An informal term commonly used for a software defect.

**KEY TAKEAWAY**
Bug and defect usually refer to the same thing; the wording depends on context.

#### QA-008-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What common informal term names the software problem?

**PRACTICAL SCENARIO**
A developer says, “Log this in our issue tracker,” after discovering a broken search filter.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Bug

**CORE CONCEPT**
An informal name for a software defect.

**WHY THIS IS CORRECT**
The team is using everyday terminology for a defect.

**TECHNICAL DEFINITION**
An informal term commonly used for a software defect.

**KEY TAKEAWAY**
Bug and defect usually refer to the same thing; the wording depends on context.

---

### 009. Error

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-009-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Error  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Error

**CORE CONCEPT**
A mistake made by a person that can introduce a defect.

**PRACTICAL EXAMPLE**
A developer misunderstands a discount rule and writes the wrong formula.

**TECHNICAL DEFINITION**
A human action that produces an incorrect outcome or work product.

**KEY TAKEAWAY**
Error is the mistake; defect is the resulting flaw; failure is observable behavior.

#### QA-009-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What term refers specifically to the human mistake?

**PRACTICAL SCENARIO**
An analyst accidentally specifies 30 days instead of 90.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Error

**CORE CONCEPT**
A mistake made by a person that can introduce a defect.

**WHY THIS IS CORRECT**
The mistake is a human action, which may introduce a defect.

**TECHNICAL DEFINITION**
A human action that produces an incorrect outcome or work product.

**KEY TAKEAWAY**
Error is the mistake; defect is the resulting flaw; failure is observable behavior.

---

### 010. Fault

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-010-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Fault  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Fault

**CORE CONCEPT**
An internal flaw in a work product; commonly a synonym for defect.

**PRACTICAL EXAMPLE**
An incorrect comparison operator is embedded in a validation routine.

**TECHNICAL DEFINITION**
A technical synonym for a defect within a work product.

**KEY TAKEAWAY**
Fault and defect commonly overlap; do not invent a universal distinction.

#### QA-010-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technical synonym for defect is often used?

**PRACTICAL SCENARIO**
A reliability engineer describes a latent internal flaw as the cause of a later malfunction.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Fault

**CORE CONCEPT**
An internal flaw in a work product; commonly a synonym for defect.

**WHY THIS IS CORRECT**
The flaw exists inside the system before the malfunction occurs.

**TECHNICAL DEFINITION**
A technical synonym for a defect within a work product.

**KEY TAKEAWAY**
Fault and defect commonly overlap; do not invent a universal distinction.

---

### 011. Failure

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-011-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Failure  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Failure

**CORE CONCEPT**
An observed event in which a system does not behave as required.

**PRACTICAL EXAMPLE**
A payment screen displays an error when a valid payment should succeed.

**TECHNICAL DEFINITION**
An event in which observed behavior deviates from required behavior.

**KEY TAKEAWAY**
A failure is observed; its underlying defect may still be unknown.

#### QA-011-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What term describes the observed deviation, not its internal cause?

**PRACTICAL SCENARIO**
A valid password is submitted, but the login screen rejects it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Failure

**CORE CONCEPT**
An observed event in which a system does not behave as required.

**WHY THIS IS CORRECT**
The running software behaves differently from what is required.

**TECHNICAL DEFINITION**
An event in which observed behavior deviates from required behavior.

**KEY TAKEAWAY**
A failure is observed; its underlying defect may still be unknown.

---

### 012. Root Cause

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-012-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Root Cause  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Root Cause

**CORE CONCEPT**
An underlying cause that, if addressed, can help prevent the problem from recurring.

**PRACTICAL EXAMPLE**
A missing requirement review allows repeated calculation defects.

**TECHNICAL DEFINITION**
An underlying cause whose correction can prevent recurrence of a problem.

**KEY TAKEAWAY**
Fixing a symptom is not necessarily fixing its underlying cause.

#### QA-012-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that underlying cause called?

**PRACTICAL SCENARIO**
Duplicate orders keep appearing; investigation finds the system lacks a safeguard against repeated submissions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Root Cause

**CORE CONCEPT**
An underlying cause that, if addressed, can help prevent the problem from recurring.

**WHY THIS IS CORRECT**
Addressing the underlying safeguard issue can prevent recurrence.

**TECHNICAL DEFINITION**
An underlying cause whose correction can prevent recurrence of a problem.

**KEY TAKEAWAY**
Fixing a symptom is not necessarily fixing its underlying cause.

---

### 013. Verification

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-013-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Verification  
**Question:** What is Verification?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Verification

**CORE CONCEPT**
Checking whether we built what the specification asks for.

**PRACTICAL EXAMPLE**
Compare a form implementation with the documented field requirements.

**TECHNICAL DEFINITION**
Evaluation of whether a work product fulfills specified requirements.

**KEY TAKEAWAY**
Verification asks whether the product is built according to the specification.

#### QA-013-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which quality activity is this?

**PRACTICAL SCENARIO**
The specification requires a 12-character minimum; the team checks that the implemented rule matches it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Verification

**CORE CONCEPT**
Checking whether we built what the specification asks for.

**WHY THIS IS CORRECT**
The comparison is against specified requirements.

**TECHNICAL DEFINITION**
Evaluation of whether a work product fulfills specified requirements.

**KEY TAKEAWAY**
Verification asks whether the product is built according to the specification.

---

### 014. Validation

**Origin:** Original list · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-014-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** QUALITY CONCEPT  
**Term:** Validation  
**Question:** What is Validation?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Validation

**CORE CONCEPT**
Checking whether we built the right product for users.

**PRACTICAL EXAMPLE**
Ask nurses to complete actual patient-registration tasks in a prototype.

**TECHNICAL DEFINITION**
Evaluation of whether a product meets intended use and stakeholder needs.

**KEY TAKEAWAY**
Validation asks whether the product meets its intended use.

#### QA-014-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity evaluates suitability for intended use?

**PRACTICAL SCENARIO**
A feature conforms to its specification, but users cannot finish their real workflow efficiently.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Validation

**CORE CONCEPT**
Checking whether we built the right product for users.

**WHY THIS IS CORRECT**
The evaluation focuses on actual user needs rather than specification conformance alone.

**TECHNICAL DEFINITION**
Evaluation of whether a product meets intended use and stakeholder needs.

**KEY TAKEAWAY**
Validation asks whether the product meets its intended use.

---

## Test Artifacts

### 015. Test Case

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-015-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST ARTIFACT  
**Term:** Test Case  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Case

**CORE CONCEPT**
A defined set of starting conditions, inputs, actions, and expected outcomes for a specific check.

**PRACTICAL EXAMPLE**
Document a valid login with credentials, steps, and the expected dashboard.

**TECHNICAL DEFINITION**
A defined set of conditions, inputs, actions, and expected outcomes for a test.

**KEY TAKEAWAY**
A scenario describes what to test; a case specifies how and what to expect.

#### QA-015-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the record?

**PRACTICAL SCENARIO**
QA writes a record with a starting state, input, actions, and expected outcome for password reset.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Case

**CORE CONCEPT**
A defined set of starting conditions, inputs, actions, and expected outcomes for a specific check.

**WHY THIS IS CORRECT**
It contains the information needed to perform and evaluate a specific test.

**TECHNICAL DEFINITION**
A defined set of conditions, inputs, actions, and expected outcomes for a test.

**KEY TAKEAWAY**
A scenario describes what to test; a case specifies how and what to expect.

---

### 016. Test Scenario

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-016-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Scenario  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Scenario

**CORE CONCEPT**
A situation that needs to be tested.

**PRACTICAL EXAMPLE**
Check whether a customer can cancel an unshipped order.

**TECHNICAL DEFINITION**
A high-level description of a situation or flow to be tested.

**KEY TAKEAWAY**
One scenario may lead to several detailed test cases.

#### QA-016-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this high-level item?

**PRACTICAL SCENARIO**
A tester lists “customer updates shipping address” without detailed inputs or steps.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Scenario

**CORE CONCEPT**
A situation that needs to be tested.

**WHY THIS IS CORRECT**
It identifies a flow to test without defining a complete procedure.

**TECHNICAL DEFINITION**
A high-level description of a situation or flow to be tested.

**KEY TAKEAWAY**
One scenario may lead to several detailed test cases.

---

### 017. Test Plan

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-017-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST ARTIFACT  
**Term:** Test Plan  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Plan

**CORE CONCEPT**
A document that explains how testing will be organized.

**PRACTICAL EXAMPLE**
Document scope, staffing, schedule, and entry and exit criteria for a release.

**TECHNICAL DEFINITION**
A plan describing testing scope, objectives, approach, resources, and schedule.

**KEY TAKEAWAY**
A strategy gives direction; a plan makes the work actionable.

#### QA-017-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it?

**PRACTICAL SCENARIO**
A QA lead prepares a document describing the upcoming release's testing goals, resources, approach, and deadlines.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Plan

**CORE CONCEPT**
A document that explains how testing will be organized.

**WHY THIS IS CORRECT**
It organizes the testing work for a specific context.

**TECHNICAL DEFINITION**
A plan describing testing scope, objectives, approach, resources, and schedule.

**KEY TAKEAWAY**
A strategy gives direction; a plan makes the work actionable.

---

### 018. Test Suite

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-018-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST ARTIFACT  
**Term:** Test Suite  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Suite

**CORE CONCEPT**
A group of tests that belong together.

**PRACTICAL EXAMPLE**
Group login, logout, and password-reset checks into an authentication collection.

**TECHNICAL DEFINITION**
A collection of test cases or procedures grouped for a testing purpose.

**KEY TAKEAWAY**
A suite is a collection; a run is one execution of that collection.

#### QA-018-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that collection?

**PRACTICAL SCENARIO**
A team runs a named collection of 20 payment checks together.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Suite

**CORE CONCEPT**
A group of tests that belong together.

**WHY THIS IS CORRECT**
Related test cases are grouped for a shared testing purpose.

**TECHNICAL DEFINITION**
A collection of test cases or procedures grouped for a testing purpose.

**KEY TAKEAWAY**
A suite is a collection; a run is one execution of that collection.

---

### 019. Test Strategy

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-019-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST ARTIFACT  
**Term:** Test Strategy  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Strategy

**CORE CONCEPT**
The general approach a team uses for testing.

**PRACTICAL EXAMPLE**
Choose API-heavy automation and risk-based manual exploration for a product.

**TECHNICAL DEFINITION**
A high-level direction for selecting and organizing testing approaches.

**KEY TAKEAWAY**
A strategy guides decisions; a plan translates them into activities.

#### QA-019-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this direction called?

**PRACTICAL SCENARIO**
QA leadership establishes a long-term approach to test levels, automation, and risk across releases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Strategy

**CORE CONCEPT**
The general approach a team uses for testing.

**WHY THIS IS CORRECT**
It sets broad testing choices rather than a release-specific schedule.

**TECHNICAL DEFINITION**
A high-level direction for selecting and organizing testing approaches.

**KEY TAKEAWAY**
A strategy guides decisions; a plan translates them into activities.

---

### 020. Severity

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-020-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Severity  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Severity

**CORE CONCEPT**
How serious the impact of a defect is.

**PRACTICAL EXAMPLE**
Classify data loss as high impact even if it occurs rarely.

**TECHNICAL DEFINITION**
The degree of impact caused by a defect.

**KEY TAKEAWAY**
Impact and urgency are separate judgments.

#### QA-020-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which defect attribute describes that difference in impact?

**PRACTICAL SCENARIO**
A typo causes little user harm, while a checkout crash prevents purchases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Severity

**CORE CONCEPT**
How serious the impact of a defect is.

**WHY THIS IS CORRECT**
The classification concerns consequences, not repair order.

**TECHNICAL DEFINITION**
The degree of impact caused by a defect.

**KEY TAKEAWAY**
Impact and urgency are separate judgments.

---

### 021. Priority

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-021-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Priority  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Priority

**CORE CONCEPT**
How urgently an item should be addressed relative to other work.

**PRACTICAL EXAMPLE**
Schedule a visible landing-page typo for immediate repair before a campaign.

**TECHNICAL DEFINITION**
The relative urgency or order in which an item should be addressed.

**KEY TAKEAWAY**
A low-impact defect can still have high priority.

#### QA-021-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which attribute distinguishes their urgency?

**PRACTICAL SCENARIO**
Two defects have similar impact, but one must be fixed before tomorrow's launch.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Priority

**CORE CONCEPT**
How urgently an item should be addressed relative to other work.

**WHY THIS IS CORRECT**
The team is deciding the order and timing of resolution.

**TECHNICAL DEFINITION**
The relative urgency or order in which an item should be addressed.

**KEY TAKEAWAY**
A low-impact defect can still have high priority.

---

### 022. Expected Result

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-022-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Expected Result  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Expected Result

**CORE CONCEPT**
What should happen during a test.

**PRACTICAL EXAMPLE**
A valid coupon should reduce a $100 order to $90.

**TECHNICAL DEFINITION**
The outcome predicted from a valid test basis or oracle.

**KEY TAKEAWAY**
Determine the expected outcome independently of the actual behavior.

#### QA-022-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that predicted outcome?

**PRACTICAL SCENARIO**
Before running a test, QA records that a valid reset link should open the password form.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Expected Result

**CORE CONCEPT**
What should happen during a test.

**WHY THIS IS CORRECT**
It is derived from the requirement before observing execution.

**TECHNICAL DEFINITION**
The outcome predicted from a valid test basis or oracle.

**KEY TAKEAWAY**
Determine the expected outcome independently of the actual behavior.

---

### 023. Actual Result

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-023-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Actual Result  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Actual Result

**CORE CONCEPT**
What really happens during a test.

**PRACTICAL EXAMPLE**
The checkout displays $95 even though the requirement specifies $90.

**TECHNICAL DEFINITION**
The outcome actually observed during test execution.

**KEY TAKEAWAY**
Compare actual and expected outcomes to evaluate a test.

#### QA-023-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the observed outcome called?

**PRACTICAL SCENARIO**
During a test, the browser shows a blank dashboard instead of a list of orders.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Actual Result

**CORE CONCEPT**
What really happens during a test.

**WHY THIS IS CORRECT**
It is what happened during execution, regardless of the prediction.

**TECHNICAL DEFINITION**
The outcome actually observed during test execution.

**KEY TAKEAWAY**
Compare actual and expected outcomes to evaluate a test.

---

### 024. Steps To Reproduce

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-024-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Steps To Reproduce  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Steps To Reproduce

**CORE CONCEPT**
Instructions to make a problem happen again.

**PRACTICAL EXAMPLE**
Record the browser, account state, and clicks needed to trigger a crash.

**TECHNICAL DEFINITION**
Actions and conditions needed to reproduce an observed issue.

**KEY TAKEAWAY**
Include relevant setup and data, not only the final click.

#### QA-024-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What should QA provide?

**PRACTICAL SCENARIO**
A developer asks QA for the precise actions and conditions that make an upload fail again.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Steps To Reproduce

**CORE CONCEPT**
Instructions to make a problem happen again.

**WHY THIS IS CORRECT**
These instructions allow another person to recreate the issue.

**TECHNICAL DEFINITION**
Actions and conditions needed to reproduce an observed issue.

**KEY TAKEAWAY**
Include relevant setup and data, not only the final click.

---

### 025. Bug Report

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-025-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST ARTIFACT  
**Term:** Bug Report  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Bug Report

**CORE CONCEPT**
A document that describes a software problem.

**PRACTICAL EXAMPLE**
Create a ticket containing a crash summary, reproduction steps, and evidence.

**TECHNICAL DEFINITION**
A record communicating an observed issue and information needed to investigate it.

**KEY TAKEAWAY**
A useful report is actionable, factual, and reproducible where possible.

#### QA-025-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it?

**PRACTICAL SCENARIO**
QA files a record with expected and actual behavior, environment, and a screenshot of a problem.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Bug Report

**CORE CONCEPT**
A document that describes a software problem.

**WHY THIS IS CORRECT**
The record communicates an issue for investigation and resolution.

**TECHNICAL DEFINITION**
A record communicating an observed issue and information needed to investigate it.

**KEY TAKEAWAY**
A useful report is actionable, factual, and reproducible where possible.

---

### 026. Requirement

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-026-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Requirement  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Requirement

**CORE CONCEPT**
Something the product must do or meet.

**PRACTICAL EXAMPLE**
Specify that a password must contain at least 12 characters.

**TECHNICAL DEFINITION**
A stated need, capability, or constraint that a product must satisfy.

**KEY TAKEAWAY**
Requirements are a test basis; ambiguous ones need clarification.

#### QA-026-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What type of product statement is this?

**PRACTICAL SCENARIO**
A stakeholder states that customers must be able to download invoices as PDFs.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Requirement

**CORE CONCEPT**
Something the product must do or meet.

**WHY THIS IS CORRECT**
It describes a capability the product must satisfy.

**TECHNICAL DEFINITION**
A stated need, capability, or constraint that a product must satisfy.

**KEY TAKEAWAY**
Requirements are a test basis; ambiguous ones need clarification.

---

### 027. Acceptance Criteria

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-027-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Acceptance Criteria  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Acceptance Criteria

**CORE CONCEPT**
Conditions that must be met to accept a feature.

**PRACTICAL EXAMPLE**
A reset link expires after 15 minutes and can be used only once.

**TECHNICAL DEFINITION**
Conditions used to determine whether a work item is acceptable.

**KEY TAKEAWAY**
Acceptance criteria are item-specific; the Definition of Done is shared across increments.

#### QA-027-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these feature-specific conditions?

**PRACTICAL SCENARIO**
Before accepting a checkout story, the team agrees that failed payments must not create orders.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Acceptance Criteria

**CORE CONCEPT**
Conditions that must be met to accept a feature.

**WHY THIS IS CORRECT**
They define what must be true to accept the work item.

**TECHNICAL DEFINITION**
Conditions used to determine whether a work item is acceptable.

**KEY TAKEAWAY**
Acceptance criteria are item-specific; the Definition of Done is shared across increments.

---

### 028. Test Environment

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-028-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Environment  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Environment

**CORE CONCEPT**
The setup where tests are performed.

**PRACTICAL EXAMPLE**
Use a QA server with a test database and sandbox payment provider.

**TECHNICAL DEFINITION**
A configured setting of systems, software, data, and dependencies for testing.

**KEY TAKEAWAY**
Environment differences can explain inconsistent results.

#### QA-028-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the combined setup?

**PRACTICAL SCENARIO**
A tester configures a browser, application version, database, and external-service sandbox before execution.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Environment

**CORE CONCEPT**
The setup where tests are performed.

**WHY THIS IS CORRECT**
It provides the conditions under which the tests run.

**TECHNICAL DEFINITION**
A configured setting of systems, software, data, and dependencies for testing.

**KEY TAKEAWAY**
Environment differences can explain inconsistent results.

---

### 029. Test Data

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-029-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Data  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Data

**CORE CONCEPT**
Information used to run tests.

**PRACTICAL EXAMPLE**
Prepare valid, expired, and malformed coupon codes for checkout tests.

**TECHNICAL DEFINITION**
Data selected or created to support test execution and evaluation.

**KEY TAKEAWAY**
Use representative data and avoid exposing real sensitive information.

#### QA-029-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these inputs called?

**PRACTICAL SCENARIO**
QA creates accounts with different roles and balances to exercise permission rules.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Data

**CORE CONCEPT**
Information used to run tests.

**WHY THIS IS CORRECT**
They are values prepared to support execution and evaluation.

**TECHNICAL DEFINITION**
Data selected or created to support test execution and evaluation.

**KEY TAKEAWAY**
Use representative data and avoid exposing real sensitive information.

---

### 030. Traceability

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-030-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Traceability  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Traceability

**CORE CONCEPT**
Being able to link requirements, tests, and results.

**PRACTICAL EXAMPLE**
Link requirement R-17 to its tests, results, and defect tickets.

**TECHNICAL DEFINITION**
The ability to establish and follow relationships between work products.

**KEY TAKEAWAY**
Traceability supports impact analysis and coverage assessment.

#### QA-030-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What capability enables this?

**PRACTICAL SCENARIO**
After a requirement changes, QA follows links to find affected checks and reports.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Traceability

**CORE CONCEPT**
Being able to link requirements, tests, and results.

**WHY THIS IS CORRECT**
Relationships between work products can be followed in either direction.

**TECHNICAL DEFINITION**
The ability to establish and follow relationships between work products.

**KEY TAKEAWAY**
Traceability supports impact analysis and coverage assessment.

---

### 031. Test Condition

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-031-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Condition  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Condition

**CORE CONCEPT**
Something specific that needs to be checked.

**PRACTICAL EXAMPLE**
Identify password expiration as an aspect to evaluate.

**TECHNICAL DEFINITION**
A testable aspect of a test object selected for evaluation.

**KEY TAKEAWAY**
Analysis identifies conditions; design derives cases from them.

#### QA-031-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that testable aspect?

**PRACTICAL SCENARIO**
While analyzing a login requirement, QA selects “account locks after repeated failures” for testing, before writing steps.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Condition

**CORE CONCEPT**
Something specific that needs to be checked.

**WHY THIS IS CORRECT**
It specifies what to evaluate without yet defining a complete case.

**TECHNICAL DEFINITION**
A testable aspect of a test object selected for evaluation.

**KEY TAKEAWAY**
Analysis identifies conditions; design derives cases from them.

---

### 032. Test Coverage

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-032-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Coverage  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Coverage

**CORE CONCEPT**
How much of a specified set of items, such as requirements or branches, is exercised by tests.

**PRACTICAL EXAMPLE**
Measure that 18 of 20 identified requirements have associated executed checks.

**TECHNICAL DEFINITION**
The extent to which specified coverage items are exercised by tests.

**KEY TAKEAWAY**
Always state what is covered and how the denominator is defined.

#### QA-032-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What general measurement is this?

**PRACTICAL SCENARIO**
QA determines that tests exercise 75 of 100 specified branches.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Coverage

**CORE CONCEPT**
How much of a specified set of items, such as requirements or branches, is exercised by tests.

**WHY THIS IS CORRECT**
It measures how much of a defined set of items is exercised.

**TECHNICAL DEFINITION**
The extent to which specified coverage items are exercised by tests.

**KEY TAKEAWAY**
Always state what is covered and how the denominator is defined.

---

### 033. Reproducibility

**Origin:** Original list · **Priority:** P1 · **Module:** Test Artifacts

#### QA-033-A · Conceptual understanding

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Reproducibility  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Reproducibility

**CORE CONCEPT**
How consistently a result can be produced again.

**PRACTICAL EXAMPLE**
Repeat an upload failure on the same build with the same file.

**TECHNICAL DEFINITION**
The ability to reproduce an observed outcome under defined conditions.

**KEY TAKEAWAY**
Intermittent problems can still be valid even if they are difficult to reproduce.

#### QA-033-B · Practical application

**FRONT**

**Header:** Test Artifacts  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What property of the result is demonstrated?

**PRACTICAL SCENARIO**
Three testers follow identical instructions and encounter the same crash every time.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Reproducibility

**CORE CONCEPT**
How consistently a result can be produced again.

**WHY THIS IS CORRECT**
The observed outcome can be recreated under defined conditions.

**TECHNICAL DEFINITION**
The ability to reproduce an observed outcome under defined conditions.

**KEY TAKEAWAY**
Intermittent problems can still be valid even if they are difficult to reproduce.

---

## Test Levels and Scope

### 034. Unit Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-034-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** Unit Testing  
**Question:** What is Unit Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Unit Testing

**CORE CONCEPT**
Testing a small piece of code on its own.

**PRACTICAL EXAMPLE**
Test a price-rounding function without a database.

**TECHNICAL DEFINITION**
Testing small individual code units, typically in isolation.

**KEY TAKEAWAY**
Unit and component testing often name the same level.

#### QA-034-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which common developer term names this test level?

**PRACTICAL SCENARIO**
A developer tests a single calculation in isolation, without external dependencies.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Unit Testing

**CORE CONCEPT**
Testing a small piece of code on its own.

**WHY THIS IS CORRECT**
The test targets an individual code unit rather than integrated parts.

**TECHNICAL DEFINITION**
Testing small individual code units, typically in isolation.

**KEY TAKEAWAY**
Unit and component testing often name the same level.

---

### 035. Component Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-035-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** Component Testing  
**Question:** What is Component Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Component Testing

**CORE CONCEPT**
Testing one component on its own.

**PRACTICAL EXAMPLE**
Test a validation component in isolation using substitute dependencies.

**TECHNICAL DEFINITION**
Testing individual components separately from the rest of a system.

**KEY TAKEAWAY**
Isolation helps locate defects before integration.

#### QA-035-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which formal test level does this describe?

**PRACTICAL SCENARIO**
An ISTQB-oriented test plan evaluates one module in isolation, before testing interactions with other modules.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Component Testing

**CORE CONCEPT**
Testing one component on its own.

**WHY THIS IS CORRECT**
The focus is an individual component; the term overlaps with unit testing.

**TECHNICAL DEFINITION**
Testing individual components separately from the rest of a system.

**KEY TAKEAWAY**
Isolation helps locate defects before integration.

---

### 036. Integration Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-036-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** Integration Testing  
**Question:** What is Integration Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Integration Testing

**CORE CONCEPT**
Checking whether connected parts work together.

**PRACTICAL EXAMPLE**
Check that the cart sends the correct amount to the payment module.

**TECHNICAL DEFINITION**
Testing interactions and interfaces between integrated components or systems.

**KEY TAKEAWAY**
Integration testing targets interfaces, not merely each part separately.

#### QA-036-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which broad test level is this?

**PRACTICAL SCENARIO**
Two working modules are connected, and QA tests whether their exchanged data is correct.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Integration Testing

**CORE CONCEPT**
Checking whether connected parts work together.

**WHY THIS IS CORRECT**
The target is the interaction between integrated parts.

**TECHNICAL DEFINITION**
Testing interactions and interfaces between integrated components or systems.

**KEY TAKEAWAY**
Integration testing targets interfaces, not merely each part separately.

---

### 037. System Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-037-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** System Testing  
**Question:** What is System Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** System Testing

**CORE CONCEPT**
Testing the whole system as a product.

**PRACTICAL EXAMPLE**
Test the complete inventory application against its documented requirements.

**TECHNICAL DEFINITION**
Testing the behavior of a complete system against its requirements.

**KEY TAKEAWAY**
System testing differs from checking an isolated component or interface.

#### QA-037-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which level is this?

**PRACTICAL SCENARIO**
QA evaluates a fully assembled booking system, including functional and performance requirements.

**Instruction:** Identify the correct term.

**BACK**

**Term:** System Testing

**CORE CONCEPT**
Testing the whole system as a product.

**WHY THIS IS CORRECT**
The whole system is evaluated against system requirements.

**TECHNICAL DEFINITION**
Testing the behavior of a complete system against its requirements.

**KEY TAKEAWAY**
System testing differs from checking an isolated component or interface.

---

### 038. Acceptance Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-038-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** Acceptance Testing  
**Question:** What is Acceptance Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Acceptance Testing

**CORE CONCEPT**
Checking whether a product is ready to be accepted.

**PRACTICAL EXAMPLE**
Evaluate whether an invoicing system is ready for business adoption.

**TECHNICAL DEFINITION**
Testing to determine whether a system is acceptable for its intended use.

**KEY TAKEAWAY**
UAT is one form of acceptance testing, not its only form.

#### QA-038-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What broad test level is this?

**PRACTICAL SCENARIO**
A customer representative checks whether the completed product satisfies agreed business needs before accepting it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Acceptance Testing

**CORE CONCEPT**
Checking whether a product is ready to be accepted.

**WHY THIS IS CORRECT**
The purpose is deciding acceptability for intended use.

**TECHNICAL DEFINITION**
Testing to determine whether a system is acceptable for its intended use.

**KEY TAKEAWAY**
UAT is one form of acceptance testing, not its only form.

---

### 039. End-to-end Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Levels and Scope

#### QA-039-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST SCOPE  
**Term:** End-to-end Testing  
**Question:** What is End-to-end Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** End-to-end Testing

**CORE CONCEPT**
Testing a full process from start to finish.

**PRACTICAL EXAMPLE**
Place an order, pay, update inventory, and receive the confirmation.

**TECHNICAL DEFINITION**
Testing a complete business flow across relevant integrated parts.

**KEY TAKEAWAY**
End-to-end describes scope, not a separate formal ISTQB test level.

#### QA-039-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which scope is this?

**PRACTICAL SCENARIO**
QA follows a booking from the initial search through payment and confirmation across integrated services.

**Instruction:** Identify the correct term.

**BACK**

**Term:** End-to-end Testing

**CORE CONCEPT**
Testing a full process from start to finish.

**WHY THIS IS CORRECT**
The test follows a complete business journey across relevant parts.

**TECHNICAL DEFINITION**
Testing a complete business flow across relevant integrated parts.

**KEY TAKEAWAY**
End-to-end describes scope, not a separate formal ISTQB test level.

---

### 040. UAT

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-040-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Levels and scope  
**Category:** TEST LEVEL  
**Term:** UAT  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** UAT

**CORE CONCEPT**
User acceptance testing (UAT) checks whether software meets the intended users’ business needs.

**PRACTICAL EXAMPLE**
Warehouse employees validate scanning and dispatch workflows.

**TECHNICAL DEFINITION**
Acceptance testing focused on intended users and their business needs.

**KEY TAKEAWAY**
UAT focuses on business suitability, not developer-level code checks.

#### QA-040-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which acceptance-testing subtype is this?

**PRACTICAL SCENARIO**
Intended business users run realistic tasks to decide whether a system meets their operational needs.

**Instruction:** Identify the correct term.

**BACK**

**Term:** UAT

**CORE CONCEPT**
User acceptance testing (UAT) checks whether software meets the intended users’ business needs.

**WHY THIS IS CORRECT**
The evaluation is performed from the intended users' perspective.

**TECHNICAL DEFINITION**
Acceptance testing focused on intended users and their business needs.

**KEY TAKEAWAY**
UAT focuses on business suitability, not developer-level code checks.

---

### 041. Smoke Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-041-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Test objectives and types  
**Category:** TEST TYPE / PURPOSE  
**Term:** Smoke Testing  
**Question:** What is Smoke Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Smoke Testing

**CORE CONCEPT**
Quick checks to see if a build is ready for more testing.

**PRACTICAL EXAMPLE**
After deployment to QA, check login, search, and checkout before deeper tests.

**TECHNICAL DEFINITION**
Broad, shallow checks of critical functions to assess build testability.

**KEY TAKEAWAY**
Smoke checks are broad and shallow; terminology can vary by team.

#### QA-041-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this called?

**PRACTICAL SCENARIO**
A new build arrives; QA runs a broad set of basic critical checks to decide whether detailed testing can begin.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Smoke Testing

**CORE CONCEPT**
Quick checks to see if a build is ready for more testing.

**WHY THIS IS CORRECT**
The checks quickly assess overall build testability.

**TECHNICAL DEFINITION**
Broad, shallow checks of critical functions to assess build testability.

**KEY TAKEAWAY**
Smoke checks are broad and shallow; terminology can vary by team.

---

### 042. Sanity Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-042-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Test objectives and types  
**Category:** TEST TYPE / PURPOSE  
**Term:** Sanity Testing  
**Question:** What is Sanity Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Sanity Testing

**CORE CONCEPT**
A quick, narrow check of a changed area; the exact meaning varies by team.

**PRACTICAL EXAMPLE**
After a small date-filter change, quickly check the affected filtering area.

**TECHNICAL DEFINITION**
A narrow, quick check of a specific changed area; usage varies by team.

**KEY TAKEAWAY**
Sanity testing is a convention; agree on its meaning within the team.

#### QA-042-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which common testing label fits?

**PRACTICAL SCENARIO**
A team uses a narrow, rapid confidence check of a recently changed search feature before broader checks.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Sanity Testing

**CORE CONCEPT**
A quick, narrow check of a changed area; the exact meaning varies by team.

**WHY THIS IS CORRECT**
The scope is a targeted sanity check rather than a broad build check.

**TECHNICAL DEFINITION**
A narrow, quick check of a specific changed area; usage varies by team.

**KEY TAKEAWAY**
Sanity testing is a convention; agree on its meaning within the team.

---

### 043. Regression Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-043-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Test objectives and types  
**Category:** TEST TYPE / PURPOSE  
**Term:** Regression Testing  
**Question:** What is Regression Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Regression Testing

**CORE CONCEPT**
Checking that changes did not break existing features.

**PRACTICAL EXAMPLE**
After changing tax calculation, verify existing coupon and refund flows still work.

**TECHNICAL DEFINITION**
Testing for unintended effects of changes on existing behavior.

**KEY TAKEAWAY**
Regression checks for unintended effects; confirmation checks the specific fix.

#### QA-043-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which purpose is this?

**PRACTICAL SCENARIO**
A new profile feature ships to QA, and testers rerun unchanged account and notification flows to detect unintended effects.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Regression Testing

**CORE CONCEPT**
Checking that changes did not break existing features.

**WHY THIS IS CORRECT**
The focus is detecting side effects of the change on existing behavior.

**TECHNICAL DEFINITION**
Testing for unintended effects of changes on existing behavior.

**KEY TAKEAWAY**
Regression checks for unintended effects; confirmation checks the specific fix.

---

### 044. Retesting

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-044-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Test objectives and types  
**Category:** TEST TYPE / PURPOSE  
**Term:** Retesting  
**Question:** What is Retesting?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Retesting

**CORE CONCEPT**
Checking again to see if a specific bug is fixed.

**PRACTICAL EXAMPLE**
Repeat the failed checkout case after the developer fixes it.

**TECHNICAL DEFINITION**
Testing performed to confirm that a reported defect has been fixed.

**KEY TAKEAWAY**
Retesting and confirmation testing usually refer to the same purpose.

#### QA-044-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What common synonym for confirmation testing describes this?

**PRACTICAL SCENARIO**
A ticket says password reset previously returned an error. QA reruns the exact failing case after repair.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Retesting

**CORE CONCEPT**
Checking again to see if a specific bug is fixed.

**WHY THIS IS CORRECT**
The goal is confirming the reported defect was corrected.

**TECHNICAL DEFINITION**
Testing performed to confirm that a reported defect has been fixed.

**KEY TAKEAWAY**
Retesting and confirmation testing usually refer to the same purpose.

---

### 045. Functional Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Levels and Scope

#### QA-045-A · Conceptual understanding

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Test objectives and types  
**Category:** TEST TYPE / PURPOSE  
**Term:** Functional Testing  
**Question:** What is Functional Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Functional Testing

**CORE CONCEPT**
Checking what the software does.

**PRACTICAL EXAMPLE**
Verify that adding a product increases the cart quantity.

**TECHNICAL DEFINITION**
Testing the functions a system is required to perform.

**KEY TAKEAWAY**
Functional testing checks behavior; non-functional testing evaluates quality characteristics.

#### QA-045-B · Practical application

**FRONT**

**Header:** Test Levels and Scope  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type of testing is this?

**PRACTICAL SCENARIO**
QA checks that a user can create, edit, and delete an address according to business rules.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Functional Testing

**CORE CONCEPT**
Checking what the software does.

**WHY THIS IS CORRECT**
The tests evaluate what functions the system performs.

**TECHNICAL DEFINITION**
Testing the functions a system is required to perform.

**KEY TAKEAWAY**
Functional testing checks behavior; non-functional testing evaluates quality characteristics.

---

## Test Types and Approaches

### 046. Non-functional Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Types and Approaches

#### QA-046-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Non-functional Testing  
**Question:** What is Non-functional Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Non-functional Testing

**CORE CONCEPT**
Checking how well the system works, not just what it does.

**PRACTICAL EXAMPLE**
Measure page response time and evaluate keyboard accessibility.

**TECHNICAL DEFINITION**
Testing quality characteristics other than functional behavior.

**KEY TAKEAWAY**
A feature can work correctly and still fail non-functional requirements.

#### QA-046-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What broad testing type covers these qualities?

**PRACTICAL SCENARIO**
A feature returns correct results, but QA evaluates its speed, ease of use, and reliability.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Non-functional Testing

**CORE CONCEPT**
Checking how well the system works, not just what it does.

**WHY THIS IS CORRECT**
The focus is quality characteristics beyond functional correctness.

**TECHNICAL DEFINITION**
Testing quality characteristics other than functional behavior.

**KEY TAKEAWAY**
A feature can work correctly and still fail non-functional requirements.

---

### 047. Performance Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-047-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Performance Testing  
**Question:** What is Performance Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Performance Testing

**CORE CONCEPT**
Checking how fast and efficient a system is.

**PRACTICAL EXAMPLE**
Measure API latency, throughput, and CPU usage under a defined workload.

**TECHNICAL DEFINITION**
Testing response times, throughput, and resource use under defined conditions.

**KEY TAKEAWAY**
Load, stress, and soak testing are more specific performance approaches.

#### QA-047-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What broad testing type is this?

**PRACTICAL SCENARIO**
QA records response-time percentiles, requests per second, and resource consumption.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Performance Testing

**CORE CONCEPT**
Checking how fast and efficient a system is.

**WHY THIS IS CORRECT**
The measurements evaluate efficiency and responsiveness.

**TECHNICAL DEFINITION**
Testing response times, throughput, and resource use under defined conditions.

**KEY TAKEAWAY**
Load, stress, and soak testing are more specific performance approaches.

---

### 048. Load Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-048-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Load Testing  
**Question:** What is Load Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Load Testing

**CORE CONCEPT**
Checking how a system works under expected traffic.

**PRACTICAL EXAMPLE**
Simulate the expected peak of 500 concurrent shoppers.

**TECHNICAL DEFINITION**
Performance testing under specified or anticipated workloads.

**KEY TAKEAWAY**
Load testing uses specified workloads; stress testing pushes beyond normal limits.

#### QA-048-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which performance subtype is this?

**PRACTICAL SCENARIO**
QA runs anticipated holiday traffic and checks whether the response-time target is met.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Load Testing

**CORE CONCEPT**
Checking how a system works under expected traffic.

**WHY THIS IS CORRECT**
The workload represents expected operating demand.

**TECHNICAL DEFINITION**
Performance testing under specified or anticipated workloads.

**KEY TAKEAWAY**
Load testing uses specified workloads; stress testing pushes beyond normal limits.

---

### 049. Stress Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-049-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Stress Testing  
**Question:** What is Stress Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Stress Testing

**CORE CONCEPT**
Checking what happens when a system is pushed beyond its limits.

**PRACTICAL EXAMPLE**
Increase simulated traffic beyond capacity and observe graceful degradation.

**TECHNICAL DEFINITION**
Testing behavior under workloads or resource constraints beyond normal limits.

**KEY TAKEAWAY**
Stress tests investigate limits and behavior under abnormal pressure.

#### QA-049-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which subtype is this?

**PRACTICAL SCENARIO**
QA intentionally exceeds the expected workload to find the breaking point and evaluate behavior under overload.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Stress Testing

**CORE CONCEPT**
Checking what happens when a system is pushed beyond its limits.

**WHY THIS IS CORRECT**
The system is pushed beyond normal operating conditions.

**TECHNICAL DEFINITION**
Testing behavior under workloads or resource constraints beyond normal limits.

**KEY TAKEAWAY**
Stress tests investigate limits and behavior under abnormal pressure.

---

### 050. Security Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-050-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Security Testing  
**Question:** What is Security Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Security Testing

**CORE CONCEPT**
Checking whether a system protects its data and access.

**PRACTICAL EXAMPLE**
Check that users cannot access another customer's order.

**TECHNICAL DEFINITION**
Testing protection of information and functions against unauthorized actions.

**KEY TAKEAWAY**
Use authorized environments and distinguish identity from permissions.

#### QA-050-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What testing type is this?

**PRACTICAL SCENARIO**
QA tests access controls, data protection, and resistance to unauthorized actions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Security Testing

**CORE CONCEPT**
Checking whether a system protects its data and access.

**WHY THIS IS CORRECT**
The purpose is assessing protection of resources and information.

**TECHNICAL DEFINITION**
Testing protection of information and functions against unauthorized actions.

**KEY TAKEAWAY**
Use authorized environments and distinguish identity from permissions.

---

### 051. Usability Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-051-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Usability Testing  
**Question:** What is Usability Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Usability Testing

**CORE CONCEPT**
Checking how easy a product is to use.

**PRACTICAL EXAMPLE**
Observe new users trying to book a ticket without instructions.

**TECHNICAL DEFINITION**
Testing how effectively and easily intended users can perform tasks.

**KEY TAKEAWAY**
Usability concerns the quality of interaction, not simply whether a feature works.

#### QA-051-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which quality characteristic is under test?

**PRACTICAL SCENARIO**
Participants complete common tasks while QA measures errors, effort, and satisfaction.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Usability Testing

**CORE CONCEPT**
Checking how easy a product is to use.

**WHY THIS IS CORRECT**
The study evaluates how effectively and easily users interact with the product.

**TECHNICAL DEFINITION**
Testing how effectively and easily intended users can perform tasks.

**KEY TAKEAWAY**
Usability concerns the quality of interaction, not simply whether a feature works.

---

### 052. Accessibility Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-052-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Accessibility Testing  
**Question:** What is Accessibility Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Accessibility Testing

**CORE CONCEPT**
Checking whether people with disabilities can use a product.

**PRACTICAL EXAMPLE**
Navigate checkout with a keyboard and screen reader.

**TECHNICAL DEFINITION**
Testing whether people with diverse abilities can access and use a product.

**KEY TAKEAWAY**
Accessibility supports inclusion and overlaps with, but is not identical to, usability.

#### QA-052-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing type is this?

**PRACTICAL SCENARIO**
QA checks focus order, alternative text, contrast, and accessible names.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Accessibility Testing

**CORE CONCEPT**
Checking whether people with disabilities can use a product.

**WHY THIS IS CORRECT**
The checks assess whether people with diverse abilities can use the product.

**TECHNICAL DEFINITION**
Testing whether people with diverse abilities can access and use a product.

**KEY TAKEAWAY**
Accessibility supports inclusion and overlaps with, but is not identical to, usability.

---

### 053. Compatibility Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-053-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Compatibility Testing  
**Question:** What is Compatibility Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Compatibility Testing

**CORE CONCEPT**
Checking whether software works with different systems or environments.

**PRACTICAL EXAMPLE**
Verify an app works across supported operating systems and coexists with required tools.

**TECHNICAL DEFINITION**
Testing operation across specified environments or alongside other products.

**KEY TAKEAWAY**
Cross-browser testing is a narrower compatibility concern.

#### QA-053-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which broad testing type is this?

**PRACTICAL SCENARIO**
QA checks a desktop product on supported OS versions and alongside a required security client.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Compatibility Testing

**CORE CONCEPT**
Checking whether software works with different systems or environments.

**WHY THIS IS CORRECT**
The target is operation in specified environments and with other products.

**TECHNICAL DEFINITION**
Testing operation across specified environments or alongside other products.

**KEY TAKEAWAY**
Cross-browser testing is a narrower compatibility concern.

---

### 054. Cross-browser Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-054-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Cross-browser Testing  
**Question:** What is Cross-browser Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Cross-browser Testing

**CORE CONCEPT**
Checking that a website works in different browsers.

**PRACTICAL EXAMPLE**
Check the same checkout flow in Chrome, Firefox, and Safari.

**TECHNICAL DEFINITION**
Testing web application behavior across supported browsers and versions.

**KEY TAKEAWAY**
Browser compatibility is distinct from testing screen sizes.

#### QA-054-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type is this?

**PRACTICAL SCENARIO**
A layout works in one browser but fails in another. QA systematically tests supported browser engines.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Cross-browser Testing

**CORE CONCEPT**
Checking that a website works in different browsers.

**WHY THIS IS CORRECT**
The comparison focuses on web browser differences.

**TECHNICAL DEFINITION**
Testing web application behavior across supported browsers and versions.

**KEY TAKEAWAY**
Browser compatibility is distinct from testing screen sizes.

---

### 055. Responsive Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-055-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Responsive Testing  
**Question:** What is Responsive Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Responsive Testing

**CORE CONCEPT**
Checking whether a layout adapts to different screen sizes.

**PRACTICAL EXAMPLE**
Check that a navigation menu adapts from desktop to mobile widths.

**TECHNICAL DEFINITION**
Testing layout and usability across viewport sizes and orientations.

**KEY TAKEAWAY**
Responsive testing can be performed within one browser.

#### QA-055-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type is this?

**PRACTICAL SCENARIO**
QA resizes the viewport and rotates a tablet, looking for clipped controls or horizontal scrolling.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Responsive Testing

**CORE CONCEPT**
Checking whether a layout adapts to different screen sizes.

**WHY THIS IS CORRECT**
The target is layout adaptation to viewport dimensions and orientation.

**TECHNICAL DEFINITION**
Testing layout and usability across viewport sizes and orientations.

**KEY TAKEAWAY**
Responsive testing can be performed within one browser.

---

### 056. Localization Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-056-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Localization Testing  
**Question:** What is Localization Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Localization Testing

**CORE CONCEPT**
Checking that a product fits a specific language and region.

**PRACTICAL EXAMPLE**
Verify Spanish translations, Colombian currency, and regional date formats.

**TECHNICAL DEFINITION**
Testing adaptation to a target language, locale, and culture.

**KEY TAKEAWAY**
Localization targets one locale; internationalization checks readiness for many.

#### QA-056-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type is this?

**PRACTICAL SCENARIO**
For a French release, QA checks translations, decimal separators, and region-specific content.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Localization Testing

**CORE CONCEPT**
Checking that a product fits a specific language and region.

**WHY THIS IS CORRECT**
The evaluation targets suitability for a specific locale.

**TECHNICAL DEFINITION**
Testing adaptation to a target language, locale, and culture.

**KEY TAKEAWAY**
Localization targets one locale; internationalization checks readiness for many.

---

### 057. Exploratory Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Types and Approaches

#### QA-057-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Exploratory Testing  
**Question:** What is Exploratory Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Exploratory Testing

**CORE CONCEPT**
An approach in which learning about software, designing tests, and executing them happen together.

**PRACTICAL EXAMPLE**
Explore a new search feature and adjust the next checks based on discoveries.

**TECHNICAL DEFINITION**
Testing in which learning, design, and execution inform each other.

**KEY TAKEAWAY**
Exploration is purposeful and can be documented; it is not just random clicking.

#### QA-057-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
A tester learns how discounts work while designing and executing new checks in response to observations.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Exploratory Testing

**CORE CONCEPT**
An approach in which learning about software, designing tests, and executing them happen together.

**WHY THIS IS CORRECT**
Learning, test design, and execution influence each other.

**TECHNICAL DEFINITION**
Testing in which learning, design, and execution inform each other.

**KEY TAKEAWAY**
Exploration is purposeful and can be documented; it is not just random clicking.

---

### 058. Ad Hoc Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-058-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Ad Hoc Testing  
**Question:** What is Ad Hoc Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Ad Hoc Testing

**CORE CONCEPT**
Informal testing without a written plan or script.

**PRACTICAL EXAMPLE**
Try unexpected combinations of menu actions without a prepared procedure.

**TECHNICAL DEFINITION**
Informal testing without a predefined structured procedure.

**KEY TAKEAWAY**
Ad hoc and exploratory testing can overlap; exploration can be much more structured.

#### QA-058-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is commonly used?

**PRACTICAL SCENARIO**
A tester informally tries several quick actions with no written script or defined session structure.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Ad Hoc Testing

**CORE CONCEPT**
Informal testing without a written plan or script.

**WHY THIS IS CORRECT**
The activity is informal and lacks a predefined structured procedure.

**TECHNICAL DEFINITION**
Informal testing without a predefined structured procedure.

**KEY TAKEAWAY**
Ad hoc and exploratory testing can overlap; exploration can be much more structured.

---

### 059. Scripted Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-059-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Scripted Testing  
**Question:** What is Scripted Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Scripted Testing

**CORE CONCEPT**
Testing by following prepared instructions.

**PRACTICAL EXAMPLE**
Follow documented password-reset steps with specified inputs and outcomes.

**TECHNICAL DEFINITION**
Testing performed by following predefined test procedures.

**KEY TAKEAWAY**
Scripted testing can be manual or automated.

#### QA-059-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which execution approach is this?

**PRACTICAL SCENARIO**
A tester repeats a prepared sequence of checkout actions exactly as written.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Scripted Testing

**CORE CONCEPT**
Testing by following prepared instructions.

**WHY THIS IS CORRECT**
The actions follow a predefined test procedure.

**TECHNICAL DEFINITION**
Testing performed by following predefined test procedures.

**KEY TAKEAWAY**
Scripted testing can be manual or automated.

---

### 060. Black-box Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Types and Approaches

#### QA-060-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Black-box Testing  
**Question:** What is Black-box Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Black-box Testing

**CORE CONCEPT**
Testing inputs and outputs without using internal code structure.

**PRACTICAL EXAMPLE**
Test a login form using valid and invalid credentials without inspecting code.

**TECHNICAL DEFINITION**
Testing based on external behavior rather than internal implementation structure.

**KEY TAKEAWAY**
Black-box describes the basis of design, not who performs the test.

#### QA-060-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
QA derives checks exclusively from the public requirements and observable inputs and outputs.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Black-box Testing

**CORE CONCEPT**
Testing inputs and outputs without using internal code structure.

**WHY THIS IS CORRECT**
Internal implementation structure is not used to design the tests.

**TECHNICAL DEFINITION**
Testing based on external behavior rather than internal implementation structure.

**KEY TAKEAWAY**
Black-box describes the basis of design, not who performs the test.

---

### 061. White-box Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Types and Approaches

#### QA-061-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** White-box Testing  
**Question:** What is White-box Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** White-box Testing

**CORE CONCEPT**
Designing tests by looking at internal code or structure.

**PRACTICAL EXAMPLE**
Design checks to execute both outcomes of a code-level condition.

**TECHNICAL DEFINITION**
Testing derived from the internal structure of a test object.

**KEY TAKEAWAY**
White-box testing requires structural information, not necessarily UI access.

#### QA-061-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
A tester studies a function's control flow and selects inputs to cover its branches.

**Instruction:** Identify the correct term.

**BACK**

**Term:** White-box Testing

**CORE CONCEPT**
Designing tests by looking at internal code or structure.

**WHY THIS IS CORRECT**
The test design is based on internal structure.

**TECHNICAL DEFINITION**
Testing derived from the internal structure of a test object.

**KEY TAKEAWAY**
White-box testing requires structural information, not necessarily UI access.

---

### 062. Grey-box Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-062-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Grey-box Testing  
**Question:** What is Grey-box Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Grey-box Testing

**CORE CONCEPT**
Testing from outside with some knowledge of how the system works.

**PRACTICAL EXAMPLE**
Use knowledge of database constraints to guide external API checks.

**TECHNICAL DEFINITION**
Testing external behavior informed by partial knowledge of internal implementation.

**KEY TAKEAWAY**
Grey-box combines external observation with partial implementation insight.

#### QA-062-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach fits?

**PRACTICAL SCENARIO**
QA tests the public interface but uses partial knowledge of caching and persistence to choose cases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Grey-box Testing

**CORE CONCEPT**
Testing from outside with some knowledge of how the system works.

**WHY THIS IS CORRECT**
External behavior is tested with some internal knowledge.

**TECHNICAL DEFINITION**
Testing external behavior informed by partial knowledge of internal implementation.

**KEY TAKEAWAY**
Grey-box combines external observation with partial implementation insight.

---

### 063. Alpha Testing

**Origin:** Original list · **Priority:** P3 · **Module:** Test Types and Approaches

#### QA-063-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Alpha Testing  
**Question:** What is Alpha Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Alpha Testing

**CORE CONCEPT**
Early testing in a controlled environment before wider use.

**PRACTICAL EXAMPLE**
Invite representative users to a controlled pre-release evaluation at the developer's site.

**TECHNICAL DEFINITION**
Acceptance testing conducted in a developer-controlled environment before broader release.

**KEY TAKEAWAY**
Alpha and beta differ mainly in the evaluation setting and participants.

#### QA-063-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which acceptance-testing subtype is this?

**PRACTICAL SCENARIO**
Before a public preview, potential users evaluate an early build in a developer-controlled setting.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Alpha Testing

**CORE CONCEPT**
Early testing in a controlled environment before wider use.

**WHY THIS IS CORRECT**
The environment is controlled by the developing organization.

**TECHNICAL DEFINITION**
Acceptance testing conducted in a developer-controlled environment before broader release.

**KEY TAKEAWAY**
Alpha and beta differ mainly in the evaluation setting and participants.

---

### 064. Beta Testing

**Origin:** Original list · **Priority:** P3 · **Module:** Test Types and Approaches

#### QA-064-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Beta Testing  
**Question:** What is Beta Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Beta Testing

**CORE CONCEPT**
Real users try a pre-release product in their own environment.

**PRACTICAL EXAMPLE**
Distribute a pre-release app to selected customers for everyday use.

**TECHNICAL DEFINITION**
Acceptance testing by potential users in their own operating environments before general release.

**KEY TAKEAWAY**
Beta feedback complements formal testing; it does not replace it.

#### QA-064-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which subtype is this?

**PRACTICAL SCENARIO**
Real users install a preview in their own environments and submit feedback before general availability.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Beta Testing

**CORE CONCEPT**
Real users try a pre-release product in their own environment.

**WHY THIS IS CORRECT**
Potential users evaluate the product outside the developer-controlled setting.

**TECHNICAL DEFINITION**
Acceptance testing by potential users in their own operating environments before general release.

**KEY TAKEAWAY**
Beta feedback complements formal testing; it does not replace it.

---

### 065. Mobile Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Types and Approaches

#### QA-065-A · Conceptual understanding

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Software testing  
**Category:** TEST TYPE / APPROACH  
**Term:** Mobile Testing  
**Question:** What is Mobile Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Mobile Testing

**CORE CONCEPT**
Checking how an app works on mobile devices.

**PRACTICAL EXAMPLE**
Check an app when a phone rotates, loses connectivity, or receives a call.

**TECHNICAL DEFINITION**
Testing mobile applications across relevant devices and mobile operating conditions.

**KEY TAKEAWAY**
Mobile testing includes device-specific behavior, not just small screen layouts.

#### QA-065-B · Practical application

**FRONT**

**Header:** Test Types and Approaches  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing area is this?

**PRACTICAL SCENARIO**
QA exercises an Android and iOS app across devices, permissions, interruptions, and network changes.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Mobile Testing

**CORE CONCEPT**
Checking how an app works on mobile devices.

**WHY THIS IS CORRECT**
The tests target mobile platforms and operating conditions.

**TECHNICAL DEFINITION**
Testing mobile applications across relevant devices and mobile operating conditions.

**KEY TAKEAWAY**
Mobile testing includes device-specific behavior, not just small screen layouts.

---

## Test Design and Coverage

### 066. Test Design

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-066-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Test Design  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Design

**CORE CONCEPT**
Turning what needs testing into specific test cases.

**PRACTICAL EXAMPLE**
Turn identified password rules into concrete inputs and expected outcomes.

**TECHNICAL DEFINITION**
The activity of deriving test cases and related testware from test conditions.

**KEY TAKEAWAY**
Analysis decides what to test; design decides how to test it.

#### QA-066-B · Practical application

**FRONT**

**Header:** Software Testing  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
After choosing what to test, QA derives specific cases and expected results from those conditions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Design

**CORE CONCEPT**
Turning what needs testing into specific test cases.

**WHY THIS IS CORRECT**
The test conditions are being transformed into executable test cases.

**TECHNICAL DEFINITION**
The activity of deriving test cases and related testware from test conditions.

**KEY TAKEAWAY**
Analysis decides what to test; design decides how to test it.

---

### 067. Equivalence Partitioning

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-067-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** Equivalence Partitioning  
**Question:** What is Equivalence Partitioning?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Equivalence Partitioning

**CORE CONCEPT**
Dividing values into groups that should behave the same way.

**PRACTICAL EXAMPLE**
For ages 18–65, choose one representative from each valid and invalid group.

**TECHNICAL DEFINITION**
A technique that groups inputs or other items expected to behave alike and selects representatives.

**KEY TAKEAWAY**
Select representatives from valid and invalid partitions.

#### QA-067-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A field accepts values 1–10. QA divides inputs into below range, in range, and above range, then chooses one from each.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Equivalence Partitioning

**CORE CONCEPT**
Dividing values into groups that should behave the same way.

**WHY THIS IS CORRECT**
Each group is expected to behave similarly, so representative values are selected.

**TECHNICAL DEFINITION**
A technique that groups inputs or other items expected to behave alike and selects representatives.

**KEY TAKEAWAY**
Select representatives from valid and invalid partitions.

---

### 068. Boundary Value Analysis

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-068-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** Boundary Value Analysis  
**Question:** What is Boundary Value Analysis?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Boundary Value Analysis

**CORE CONCEPT**
Testing values at and around the edges of allowed ranges.

**PRACTICAL EXAMPLE**
For a 1–100 quantity rule, test values around 1 and 100.

**TECHNICAL DEFINITION**
A technique targeting boundaries of ordered equivalence partitions and nearby values.

**KEY TAKEAWAY**
Boundaries are useful because off-by-one defects often occur there.

#### QA-068-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A field permits 10–50 characters. QA chooses 9, 10, 11, 49, 50, and 51.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Boundary Value Analysis

**CORE CONCEPT**
Testing values at and around the edges of allowed ranges.

**WHY THIS IS CORRECT**
The chosen values lie on and immediately beside ordered boundaries.

**TECHNICAL DEFINITION**
A technique targeting boundaries of ordered equivalence partitions and nearby values.

**KEY TAKEAWAY**
Boundaries are useful because off-by-one defects often occur there.

---

### 069. Decision Table Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-069-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** Decision Table Testing  
**Question:** What is Decision Table Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Decision Table Testing

**CORE CONCEPT**
Testing combinations of conditions and their outcomes.

**PRACTICAL EXAMPLE**
Create rules for discounts based on membership and coupon validity.

**TECHNICAL DEFINITION**
A technique deriving tests from combinations of conditions and corresponding actions.

**KEY TAKEAWAY**
Use decision tables for business rules with multiple interacting conditions.

#### QA-069-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A tester enumerates combinations of account status and payment method, mapping each combination to an expected action.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Decision Table Testing

**CORE CONCEPT**
Testing combinations of conditions and their outcomes.

**WHY THIS IS CORRECT**
Condition combinations and their resulting actions form the design basis.

**TECHNICAL DEFINITION**
A technique deriving tests from combinations of conditions and corresponding actions.

**KEY TAKEAWAY**
Use decision tables for business rules with multiple interacting conditions.

---

### 070. State Transition Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-070-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** State Transition Testing  
**Question:** What is State Transition Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** State Transition Testing

**CORE CONCEPT**
Testing how a system moves from one state to another.

**PRACTICAL EXAMPLE**
Check transitions from Pending to Paid, Shipped, and Canceled.

**TECHNICAL DEFINITION**
A technique deriving tests from states, events, and valid or invalid transitions.

**KEY TAKEAWAY**
Use it when the result depends on prior state, not only current input.

#### QA-070-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
An account locks after three failed attempts; QA tests events, allowed state changes, and prohibited transitions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** State Transition Testing

**CORE CONCEPT**
Testing how a system moves from one state to another.

**WHY THIS IS CORRECT**
The tests are derived from states, events, and transitions.

**TECHNICAL DEFINITION**
A technique deriving tests from states, events, and valid or invalid transitions.

**KEY TAKEAWAY**
Use it when the result depends on prior state, not only current input.

---

### 071. Use Case Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-071-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** Use Case Testing  
**Question:** What is Use Case Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Use Case Testing

**CORE CONCEPT**
Designing tests from documented use cases, including the main and alternative interaction flows.

**PRACTICAL EXAMPLE**
Test the main and alternative flows of a library-book borrowing use case.

**Visual outcomes:** Loan approved · Limit reached · Book unavailable

**TECHNICAL DEFINITION**
A black-box test technique in which test cases are derived from the behavior and interaction flows described by use cases.

**KEY TAKEAWAY**
Focus on actor goals and interaction flows, not internal code.

#### QA-071-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
QA derives checkout cases from documented customer–system interactions, covering successful payment, decline, and cancellation.

**Visual outcomes:** Payment successful · Payment declined · Order canceled

**Instruction:** Identify the correct term.

**BACK**

**Term:** Use Case Testing

**CORE CONCEPT**
Designing tests from documented use cases, including the main and alternative interaction flows.

**WHY THIS IS CORRECT**
Documented use-case flows are the basis for the tests.

**TECHNICAL DEFINITION**
A black-box test technique in which test cases are derived from the behavior and interaction flows described by use cases.

**KEY TAKEAWAY**
Focus on actor goals and interaction flows, not internal code.

---

### 072. Pairwise Testing

**Origin:** Original list · **Priority:** P3 · **Module:** Test Design and Coverage

#### QA-072-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Black-box test design  
**Category:** TEST TECHNIQUE  
**Term:** Pairwise Testing  
**Question:** What is Pairwise Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Pairwise Testing

**CORE CONCEPT**
Selecting combinations so every feasible pair of values from different parameters is covered.

**PRACTICAL EXAMPLE**
Cover every pair of supported browser, language, and account-type values.

**TECHNICAL DEFINITION**
A combinatorial technique covering every feasible pair of parameter values.

**KEY TAKEAWAY**
Pairwise coverage does not guarantee coverage of higher-order interactions.

#### QA-072-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A team reduces a large configuration matrix while ensuring every feasible pair of values across different parameters occurs.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Pairwise Testing

**CORE CONCEPT**
Selecting combinations so every feasible pair of values from different parameters is covered.

**WHY THIS IS CORRECT**
The coverage target is pairs of parameter values rather than all combinations.

**TECHNICAL DEFINITION**
A combinatorial technique covering every feasible pair of parameter values.

**KEY TAKEAWAY**
Pairwise coverage does not guarantee coverage of higher-order interactions.

---

### 073. Error Guessing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-073-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Experience-based test design  
**Category:** TEST TECHNIQUE  
**Term:** Error Guessing  
**Question:** What is Error Guessing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Error Guessing

**CORE CONCEPT**
Using experience to guess where problems may happen.

**PRACTICAL EXAMPLE**
Try empty strings and repeated submissions because similar features failed there before.

**TECHNICAL DEFINITION**
An experience-based technique targeting likely errors, defects, and failures.

**KEY TAKEAWAY**
Use prior failures and domain knowledge, not random guessing alone.

#### QA-073-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which experience-based technique is this?

**PRACTICAL SCENARIO**
Based on previous defects, QA targets likely mistakes such as duplicate clicks and stale sessions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Error Guessing

**CORE CONCEPT**
Using experience to guess where problems may happen.

**WHY THIS IS CORRECT**
The cases are selected using experience with common defect patterns.

**TECHNICAL DEFINITION**
An experience-based technique targeting likely errors, defects, and failures.

**KEY TAKEAWAY**
Use prior failures and domain knowledge, not random guessing alone.

---

### 074. Checklist-based Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-074-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Experience-based test design  
**Category:** TEST TECHNIQUE  
**Term:** Checklist-based Testing  
**Question:** What is Checklist-based Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Checklist-based Testing

**CORE CONCEPT**
Using a checklist to guide what to test.

**PRACTICAL EXAMPLE**
Use a checklist of labels, validation, focus, and error messages on each form.

**TECHNICAL DEFINITION**
An experience-based approach using a list of items to guide testing.

**KEY TAKEAWAY**
A checklist guides coverage; a test case can specify exact data and outcomes.

#### QA-074-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
QA evaluates a feature against a reusable list of aspects without following detailed scripted steps.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Checklist-based Testing

**CORE CONCEPT**
Using a checklist to guide what to test.

**WHY THIS IS CORRECT**
The list guides what to inspect while leaving execution flexible.

**TECHNICAL DEFINITION**
An experience-based approach using a list of items to guide testing.

**KEY TAKEAWAY**
A checklist guides coverage; a test case can specify exact data and outcomes.

---

### 075. Happy Path

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-075-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Happy Path  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Happy Path

**CORE CONCEPT**
The normal successful path through a process.

**PRACTICAL EXAMPLE**
A customer selects a product, pays successfully, and receives confirmation.

**TECHNICAL DEFINITION**
A main successful flow without exceptional or error conditions.

**KEY TAKEAWAY**
A happy path is one successful flow, not complete coverage of a feature.

#### QA-075-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this path called?

**PRACTICAL SCENARIO**
QA follows the normal successful booking flow with no exceptions or alternative outcomes.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Happy Path

**CORE CONCEPT**
The normal successful path through a process.

**WHY THIS IS CORRECT**
The scenario follows the expected success route from start to finish.

**TECHNICAL DEFINITION**
A main successful flow without exceptional or error conditions.

**KEY TAKEAWAY**
A happy path is one successful flow, not complete coverage of a feature.

---

### 076. Positive Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-076-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Positive Testing  
**Question:** What is Positive Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Positive Testing

**CORE CONCEPT**
Checking that valid actions and data work correctly.

**PRACTICAL EXAMPLE**
Submit a valid email and password and verify successful login.

**TECHNICAL DEFINITION**
Testing expected behavior using valid inputs and conditions.

**KEY TAKEAWAY**
Positive tests can cover multiple valid alternatives, not just the main flow.

#### QA-076-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing approach is this?

**PRACTICAL SCENARIO**
QA enters a supported postal code and confirms that the form accepts it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Positive Testing

**CORE CONCEPT**
Checking that valid actions and data work correctly.

**WHY THIS IS CORRECT**
The test uses valid inputs to verify expected successful behavior.

**TECHNICAL DEFINITION**
Testing expected behavior using valid inputs and conditions.

**KEY TAKEAWAY**
Positive tests can cover multiple valid alternatives, not just the main flow.

---

### 077. Negative Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-077-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Negative Testing  
**Question:** What is Negative Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Negative Testing

**CORE CONCEPT**
Checking how software handles invalid actions or data.

**PRACTICAL EXAMPLE**
Submit an expired reset token and verify safe rejection.

**TECHNICAL DEFINITION**
Testing how a system handles invalid inputs or disallowed conditions.

**KEY TAKEAWAY**
A negative test passes when invalid input is handled as expected.

#### QA-077-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
QA enters an invalid quantity and checks that no order is created and a clear error appears.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Negative Testing

**CORE CONCEPT**
Checking how software handles invalid actions or data.

**WHY THIS IS CORRECT**
Invalid input is deliberately used to check appropriate handling.

**TECHNICAL DEFINITION**
Testing how a system handles invalid inputs or disallowed conditions.

**KEY TAKEAWAY**
A negative test passes when invalid input is handled as expected.

---

### 078. Statement Coverage

**Origin:** Original list · **Priority:** P2 · **Module:** Test Design and Coverage

#### QA-078-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Structural coverage  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Statement Coverage  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Statement Coverage

**CORE CONCEPT**
The proportion of executable statements that tests actually run.

**PRACTICAL EXAMPLE**
Execute 8 of a function's 10 executable statements and report 80% coverage.

**TECHNICAL DEFINITION**
The proportion of executable statements exercised by tests.

**KEY TAKEAWAY**
Full statement coverage does not necessarily imply full branch coverage.

#### QA-078-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which structural metric is this?

**PRACTICAL SCENARIO**
A coverage tool reports that 45 of 50 executable statements ran at least once.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Statement Coverage

**CORE CONCEPT**
The proportion of executable statements that tests actually run.

**WHY THIS IS CORRECT**
The numerator counts executed statements, not alternative branches.

**TECHNICAL DEFINITION**
The proportion of executable statements exercised by tests.

**KEY TAKEAWAY**
Full statement coverage does not necessarily imply full branch coverage.

---

### 079. Branch Coverage

**Origin:** Original list · **Priority:** P2 · **Module:** Test Design and Coverage

#### QA-079-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Structural coverage  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Branch Coverage  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Branch Coverage

**CORE CONCEPT**
The proportion of control-flow branches that tests actually execute.

**PRACTICAL EXAMPLE**
Exercise both the true and false outcomes of a simple if condition.

**TECHNICAL DEFINITION**
The proportion of control-flow branches exercised by tests.

**KEY TAKEAWAY**
Branch coverage is stronger than statement coverage in the usual structural model.

#### QA-079-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which structural metric is this?

**PRACTICAL SCENARIO**
A tester measures the proportion of control-flow branches executed by a test suite.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Branch Coverage

**CORE CONCEPT**
The proportion of control-flow branches that tests actually execute.

**WHY THIS IS CORRECT**
The measured items are branches of control flow.

**TECHNICAL DEFINITION**
The proportion of control-flow branches exercised by tests.

**KEY TAKEAWAY**
Branch coverage is stronger than statement coverage in the usual structural model.

---

### 080. Risk-based Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-080-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Risk-based Testing  
**Question:** What is Risk-based Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Risk-based Testing

**CORE CONCEPT**
Testing the riskiest areas first and more deeply.

**PRACTICAL EXAMPLE**
Prioritize payment accuracy over cosmetic settings because the impact is higher.

**TECHNICAL DEFINITION**
Testing in which risks drive selection, priority, and testing effort.

**KEY TAKEAWAY**
Risk is generally assessed using likelihood and impact.

#### QA-080-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
With limited time, QA assigns more depth and earlier execution to high-likelihood, high-impact failures.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Risk-based Testing

**CORE CONCEPT**
Testing the riskiest areas first and more deeply.

**WHY THIS IS CORRECT**
Risk determines the selection, order, and effort of tests.

**TECHNICAL DEFINITION**
Testing in which risks drive selection, priority, and testing effort.

**KEY TAKEAWAY**
Risk is generally assessed using likelihood and impact.

---

### 081. Test Oracle

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-081-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Test Oracle  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Oracle

**CORE CONCEPT**
A source that tells us what the correct result should be.

**PRACTICAL EXAMPLE**
Use an independently calculated tax amount to judge the application result.

**TECHNICAL DEFINITION**
A source or mechanism used to determine expected test outcomes.

**KEY TAKEAWAY**
An oracle can be a specification, model, person, or independent calculation.

#### QA-081-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What role does the table play?

**PRACTICAL SCENARIO**
QA uses an approved pricing table to determine what the checkout total should be.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Oracle

**CORE CONCEPT**
A source that tells us what the correct result should be.

**WHY THIS IS CORRECT**
It provides a trusted basis for the expected outcome.

**TECHNICAL DEFINITION**
A source or mechanism used to determine expected test outcomes.

**KEY TAKEAWAY**
An oracle can be a specification, model, person, or independent calculation.

---

### 082. Traceability Matrix

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-082-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Traceability Matrix  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Traceability Matrix

**CORE CONCEPT**
A table linking requirements to tests and related items.

**PRACTICAL EXAMPLE**
Create a table mapping each requirement ID to case IDs and execution results.

**TECHNICAL DEFINITION**
A structured mapping of relationships between requirements, tests, or other work products.

**KEY TAKEAWAY**
The matrix is an artifact; traceability is the capability it supports.

#### QA-082-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What artifact is this?

**PRACTICAL SCENARIO**
QA opens a grid showing which tests cover each requirement and where gaps exist.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Traceability Matrix

**CORE CONCEPT**
A table linking requirements to tests and related items.

**WHY THIS IS CORRECT**
The relationships are represented in a structured mapping.

**TECHNICAL DEFINITION**
A structured mapping of relationships between requirements, tests, or other work products.

**KEY TAKEAWAY**
The matrix is an artifact; traceability is the capability it supports.

---

### 083. Defect Clustering

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-083-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Defect Clustering  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Defect Clustering

**CORE CONCEPT**
Many defects tend to occur in a few areas.

**PRACTICAL EXAMPLE**
Investigate a few modules that account for most reported defects.

**TECHNICAL DEFINITION**
The tendency for defects to be concentrated in a relatively small set of components.

**KEY TAKEAWAY**
Use clustering to guide effort, but do not ignore other areas.

#### QA-083-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which principle does this illustrate?

**PRACTICAL SCENARIO**
Defect history shows that the payment and account modules contain a disproportionate share of problems.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Defect Clustering

**CORE CONCEPT**
Many defects tend to occur in a few areas.

**WHY THIS IS CORRECT**
Defects are concentrated in a relatively small part of the product.

**TECHNICAL DEFINITION**
The tendency for defects to be concentrated in a relatively small set of components.

**KEY TAKEAWAY**
Use clustering to guide effort, but do not ignore other areas.

---

### 084. Test Charter

**Origin:** Original list · **Priority:** P1 · **Module:** Test Design and Coverage

#### QA-084-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Test Charter  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Charter

**CORE CONCEPT**
A short mission that guides an exploratory test session.

**PRACTICAL EXAMPLE**
Write a mission to explore checkout recovery after interrupted payment.

**TECHNICAL DEFINITION**
A statement of the mission and scope guiding an exploratory testing session.

**KEY TAKEAWAY**
A charter guides exploration without prescribing every step.

#### QA-084-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What guiding artifact is this?

**PRACTICAL SCENARIO**
Before exploration, QA defines the area, goal, and risks to investigate in the next session.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Charter

**CORE CONCEPT**
A short mission that guides an exploratory test session.

**WHY THIS IS CORRECT**
The mission establishes the purpose and scope of the session.

**TECHNICAL DEFINITION**
A statement of the mission and scope guiding an exploratory testing session.

**KEY TAKEAWAY**
A charter guides exploration without prescribing every step.

---

### 085. Heuristics

**Origin:** Original list · **Priority:** P2 · **Module:** Test Design and Coverage

#### QA-085-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Heuristics  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Heuristics

**CORE CONCEPT**
Practical rules that help testers decide what to try.

**PRACTICAL EXAMPLE**
Use the rule of thumb that recently changed code deserves extra attention.

**TECHNICAL DEFINITION**
Experience-informed rules of thumb that guide testing decisions.

**KEY TAKEAWAY**
Heuristics suggest useful tests; they are not proof of coverage.

#### QA-085-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these guides called?

**PRACTICAL SCENARIO**
A tester uses practical patterns such as testing empty, long, and unusual inputs to decide what to try.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Heuristics

**CORE CONCEPT**
Practical rules that help testers decide what to try.

**WHY THIS IS CORRECT**
They are experience-informed shortcuts for reasoning, not guarantees.

**TECHNICAL DEFINITION**
Experience-informed rules of thumb that guide testing decisions.

**KEY TAKEAWAY**
Heuristics suggest useful tests; they are not proof of coverage.

---

### 086. Time-boxing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Design and Coverage

#### QA-086-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Time-boxing  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Time-boxing

**CORE CONCEPT**
Setting a fixed amount of time for a task.

**PRACTICAL EXAMPLE**
Allocate 30 minutes to investigate a search problem.

**TECHNICAL DEFINITION**
Allocating a fixed period for an activity.

**KEY TAKEAWAY**
A time limit bounds effort; it does not guarantee completion.

#### QA-086-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What technique manages the duration?

**PRACTICAL SCENARIO**
A team limits an exploration activity to 45 minutes before reviewing progress and deciding next steps.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Time-boxing

**CORE CONCEPT**
Setting a fixed amount of time for a task.

**WHY THIS IS CORRECT**
A fixed period has been assigned to the activity.

**TECHNICAL DEFINITION**
Allocating a fixed period for an activity.

**KEY TAKEAWAY**
A time limit bounds effort; it does not guarantee completion.

---

### 087. Session-based Testing

**Origin:** Original list · **Priority:** P3 · **Module:** Test Design and Coverage

#### QA-087-A · Conceptual understanding

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Software testing  
**Category:** TEST DESIGN / COVERAGE  
**Term:** Session-based Testing  
**Question:** What is Session-based Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Session-based Testing

**CORE CONCEPT**
Exploring software in planned sessions with notes and review.

**PRACTICAL EXAMPLE**
Run a chartered exploration session with notes and a debrief.

**TECHNICAL DEFINITION**
A structured approach organizing testing into chartered, time-limited, documented sessions.

**KEY TAKEAWAY**
Session-based testing makes exploration accountable and reviewable.

#### QA-087-B · Practical application

**FRONT**

**Header:** Test Design and Coverage  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which structured approach is this?

**PRACTICAL SCENARIO**
QA uses a defined mission, 60-minute session, recorded findings, and a review afterward.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Session-based Testing

**CORE CONCEPT**
Exploring software in planned sessions with notes and review.

**WHY THIS IS CORRECT**
The work is organized into documented, time-limited exploratory sessions.

**TECHNICAL DEFINITION**
A structured approach organizing testing into chartered, time-limited, documented sessions.

**KEY TAKEAWAY**
Session-based testing makes exploration accountable and reviewable.

---

## Agile and Processes

### 088. Agile Testing

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-088-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Agile Testing  
**Question:** What is Agile Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Agile Testing

**CORE CONCEPT**
Testing continuously as an agile team builds software.

**PRACTICAL EXAMPLE**
QA discusses acceptance criteria before coding and tests each increment as it evolves.

**TECHNICAL DEFINITION**
Testing integrated throughout iterative development with collaboration and timely feedback.

**KEY TAKEAWAY**
Quality is a whole-team responsibility throughout the iteration.

#### QA-088-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What approach is this?

**PRACTICAL SCENARIO**
Testers collaborate with developers and users throughout short iterations, providing feedback rather than waiting for a final testing phase.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Agile Testing

**CORE CONCEPT**
Testing continuously as an agile team builds software.

**WHY THIS IS CORRECT**
Testing is integrated into iterative, collaborative development.

**TECHNICAL DEFINITION**
Testing integrated throughout iterative development with collaboration and timely feedback.

**KEY TAKEAWAY**
Quality is a whole-team responsibility throughout the iteration.

---

### 089. Scrum

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-089-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Scrum  
**Question:** What is Scrum?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Scrum

**CORE CONCEPT**
A lightweight framework for solving complex problems through iterative work, inspection, and adaptation.

**PRACTICAL EXAMPLE**
A team works toward a Sprint Goal and inspects the outcome with stakeholders.

**TECHNICAL DEFINITION**
A lightweight framework for adaptive work on complex problems.

**KEY TAKEAWAY**
Scrum is a framework, not a prescriptive testing methodology.

#### QA-089-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which framework is this?

**PRACTICAL SCENARIO**
A team uses a Product Backlog, fixed-length Sprints, and recurring inspection and adaptation events.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Scrum

**CORE CONCEPT**
A lightweight framework for solving complex problems through iterative work, inspection, and adaptation.

**WHY THIS IS CORRECT**
These are characteristic elements of Scrum.

**TECHNICAL DEFINITION**
A lightweight framework for adaptive work on complex problems.

**KEY TAKEAWAY**
Scrum is a framework, not a prescriptive testing methodology.

---

### 090. Kanban

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-090-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Kanban  
**Question:** What is Kanban?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Kanban

**CORE CONCEPT**
Managing work by visualizing it and limiting work in progress.

**PRACTICAL EXAMPLE**
Visualize work on a board and limit the testing column to three items.

**TECHNICAL DEFINITION**
A strategy for optimizing flow through visualization and work-in-progress control.

**KEY TAKEAWAY**
A board alone does not make a team practice Kanban.

#### QA-090-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
A team limits simultaneous tasks and measures flow to reduce bottlenecks without requiring fixed iterations.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Kanban

**CORE CONCEPT**
Managing work by visualizing it and limiting work in progress.

**WHY THIS IS CORRECT**
Work visualization and work-in-progress limits support flow optimization.

**TECHNICAL DEFINITION**
A strategy for optimizing flow through visualization and work-in-progress control.

**KEY TAKEAWAY**
A board alone does not make a team practice Kanban.

---

### 091. Sprint

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-091-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Sprint  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Sprint

**CORE CONCEPT**
A fixed period in Scrum for working toward a goal.

**PRACTICAL EXAMPLE**
A Scrum team works toward a goal during a two-week period.

**TECHNICAL DEFINITION**
A fixed-length Scrum event of one month or less for creating value.

**KEY TAKEAWAY**
A Sprint is one month or less and has a Sprint Goal.

#### QA-091-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the event called?

**PRACTICAL SCENARIO**
A team starts a fixed-length Scrum event to create a valuable increment and inspect progress toward a goal.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Sprint

**CORE CONCEPT**
A fixed period in Scrum for working toward a goal.

**WHY THIS IS CORRECT**
It is the time container for the other Scrum events and work.

**TECHNICAL DEFINITION**
A fixed-length Scrum event of one month or less for creating value.

**KEY TAKEAWAY**
A Sprint is one month or less and has a Sprint Goal.

---

### 092. User Story

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-092-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** User Story  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** User Story

**CORE CONCEPT**
A short description of what a user needs and why.

**PRACTICAL EXAMPLE**
As a shopper, I want to save addresses so that checkout is faster.

**TECHNICAL DEFINITION**
A concise description of a user need intended to support conversation about value.

**KEY TAKEAWAY**
A user story is not a complete specification by itself.

#### QA-092-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What kind of work item is this?

**PRACTICAL SCENARIO**
A team captures a small user-centered need with its intended benefit, then discusses the details.

**Instruction:** Identify the correct term.

**BACK**

**Term:** User Story

**CORE CONCEPT**
A short description of what a user needs and why.

**WHY THIS IS CORRECT**
It expresses user value and supports conversation.

**TECHNICAL DEFINITION**
A concise description of a user need intended to support conversation about value.

**KEY TAKEAWAY**
A user story is not a complete specification by itself.

---

### 093. Epic

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-093-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Epic  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Epic

**CORE CONCEPT**
A large piece of work that can be split into smaller stories.

**PRACTICAL EXAMPLE**
Split a new payment platform into saved cards, refunds, and payment-history stories.

**TECHNICAL DEFINITION**
A large work item typically decomposed into smaller work items.

**KEY TAKEAWAY**
An epic is a common Agile convention, not an official Scrum artifact.

#### QA-093-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it commonly called?

**PRACTICAL SCENARIO**
A large initiative cannot fit into one iteration and is broken into smaller user stories.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Epic

**CORE CONCEPT**
A large piece of work that can be split into smaller stories.

**WHY THIS IS CORRECT**
The work item is large enough to require decomposition.

**TECHNICAL DEFINITION**
A large work item typically decomposed into smaller work items.

**KEY TAKEAWAY**
An epic is a common Agile convention, not an official Scrum artifact.

---

### 094. Backlog

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-094-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Backlog  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Backlog

**CORE CONCEPT**
A list of work that still needs to be done.

**PRACTICAL EXAMPLE**
Maintain an ordered list of improvements, defects, and upcoming features.

**TECHNICAL DEFINITION**
A collection of work items awaiting attention, ordered when appropriate.

**KEY TAKEAWAY**
A backlog evolves as the team learns; it is not a fixed contract.

#### QA-094-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it?

**PRACTICAL SCENARIO**
The product team consults a living collection of work items that may be addressed in the future.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Backlog

**CORE CONCEPT**
A list of work that still needs to be done.

**WHY THIS IS CORRECT**
The collection holds pending work and can be ordered.

**TECHNICAL DEFINITION**
A collection of work items awaiting attention, ordered when appropriate.

**KEY TAKEAWAY**
A backlog evolves as the team learns; it is not a fixed contract.

---

### 095. Backlog Refinement

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-095-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Backlog Refinement  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Backlog Refinement

**CORE CONCEPT**
Making upcoming work clearer and smaller.

**PRACTICAL EXAMPLE**
Clarify acceptance criteria and split a large story before planning.

**TECHNICAL DEFINITION**
Ongoing work to clarify, split, and add detail to backlog items.

**KEY TAKEAWAY**
Refinement is ongoing, not a required separate Scrum event.

#### QA-095-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What ongoing activity is this?

**PRACTICAL SCENARIO**
The team reviews upcoming items, removes ambiguity, and makes them smaller and clearer.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Backlog Refinement

**CORE CONCEPT**
Making upcoming work clearer and smaller.

**WHY THIS IS CORRECT**
The team is preparing future backlog items by adding detail.

**TECHNICAL DEFINITION**
Ongoing work to clarify, split, and add detail to backlog items.

**KEY TAKEAWAY**
Refinement is ongoing, not a required separate Scrum event.

---

### 096. Daily Standup

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-096-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Daily Standup  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Daily Standup

**CORE CONCEPT**
A short daily meeting to coordinate progress and next steps.

**PRACTICAL EXAMPLE**
Coordinate today's testing with developers in a short daily meeting.

**TECHNICAL DEFINITION**
A short daily coordination meeting; the Daily Scrum adapts work toward the Sprint Goal.

**KEY TAKEAWAY**
In Scrum, the Daily Scrum specifically adapts the plan toward the Sprint Goal.

#### QA-096-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What common meeting name fits?

**PRACTICAL SCENARIO**
Each morning, a team briefly discusses progress, obstacles, and how to coordinate the day's work.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Daily Standup

**CORE CONCEPT**
A short daily meeting to coordinate progress and next steps.

**WHY THIS IS CORRECT**
The meeting supports frequent short coordination.

**TECHNICAL DEFINITION**
A short daily coordination meeting; the Daily Scrum adapts work toward the Sprint Goal.

**KEY TAKEAWAY**
In Scrum, the Daily Scrum specifically adapts the plan toward the Sprint Goal.

---

### 097. Sprint Planning

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-097-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Sprint Planning  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Sprint Planning

**CORE CONCEPT**
Planning why, what, and how the team will work in the Sprint.

**PRACTICAL EXAMPLE**
Select a Sprint Goal and discuss how to deliver selected work.

**TECHNICAL DEFINITION**
The Scrum event that establishes the Sprint Goal, selected work, and delivery plan.

**KEY TAKEAWAY**
Planning is collaborative; it is not simply assigning tasks.

#### QA-097-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which event is this?

**PRACTICAL SCENARIO**
At the beginning of a Sprint, the Scrum Team decides why the Sprint matters, what can be done, and how to do it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Sprint Planning

**CORE CONCEPT**
Planning why, what, and how the team will work in the Sprint.

**WHY THIS IS CORRECT**
Those decisions establish the goal and delivery plan.

**TECHNICAL DEFINITION**
The Scrum event that establishes the Sprint Goal, selected work, and delivery plan.

**KEY TAKEAWAY**
Planning is collaborative; it is not simply assigning tasks.

---

### 098. Sprint Review

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-098-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Sprint Review  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Sprint Review

**CORE CONCEPT**
Reviewing the Sprint outcome and discussing what to do next.

**PRACTICAL EXAMPLE**
Show a working checkout increment and discuss feedback with stakeholders.

**TECHNICAL DEFINITION**
The Scrum event for inspecting the Sprint outcome and adapting future work with stakeholders.

**KEY TAKEAWAY**
The review is a working discussion, not just a demo or release gate.

#### QA-098-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which event is this?

**PRACTICAL SCENARIO**
At the end of a Sprint, stakeholders and the team inspect the outcome and consider changes to future work.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Sprint Review

**CORE CONCEPT**
Reviewing the Sprint outcome and discussing what to do next.

**WHY THIS IS CORRECT**
The focus is the product outcome and adaptation of future work.

**TECHNICAL DEFINITION**
The Scrum event for inspecting the Sprint outcome and adapting future work with stakeholders.

**KEY TAKEAWAY**
The review is a working discussion, not just a demo or release gate.

---

### 099. Retrospective

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-099-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Retrospective  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Retrospective

**CORE CONCEPT**
A meeting to improve how the team works.

**PRACTICAL EXAMPLE**
Discuss slow test feedback and agree to improve the pipeline next Sprint.

**TECHNICAL DEFINITION**
A Scrum event for inspecting teamwork and planning improvements in quality and effectiveness.

**KEY TAKEAWAY**
A retrospective should lead to actionable improvements.

#### QA-099-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which Scrum event is this?

**PRACTICAL SCENARIO**
The team inspects its collaboration, tools, and processes and plans improvements.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Retrospective

**CORE CONCEPT**
A meeting to improve how the team works.

**WHY THIS IS CORRECT**
The team is improving how it works rather than reviewing product features.

**TECHNICAL DEFINITION**
A Scrum event for inspecting teamwork and planning improvements in quality and effectiveness.

**KEY TAKEAWAY**
A retrospective should lead to actionable improvements.

---

### 100. Definition Of Done

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-100-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Definition Of Done  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Definition Of Done

**CORE CONCEPT**
The shared quality conditions an Increment must satisfy before it can be considered done.

**PRACTICAL EXAMPLE**
Require reviewed code, passing checks, and updated documentation for an increment.

**TECHNICAL DEFINITION**
A shared description of the quality conditions an Increment must satisfy to be considered done.

**KEY TAKEAWAY**
The Definition of Done is shared; acceptance criteria are item-specific.

#### QA-100-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this commitment?

**PRACTICAL SCENARIO**
All increments must meet the same agreed quality conditions before being called done.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Definition Of Done

**CORE CONCEPT**
The shared quality conditions an Increment must satisfy before it can be considered done.

**WHY THIS IS CORRECT**
It defines the quality state required for completed work.

**TECHNICAL DEFINITION**
A shared description of the quality conditions an Increment must satisfy to be considered done.

**KEY TAKEAWAY**
The Definition of Done is shared; acceptance criteria are item-specific.

---

### 101. Definition Of Ready

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-101-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Definition Of Ready  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Definition Of Ready

**CORE CONCEPT**
An optional team agreement about what must be clear or prepared before work begins.

**PRACTICAL EXAMPLE**
Agree that stories should have clear criteria before work begins.

**TECHNICAL DEFINITION**
An optional team agreement on when a work item is sufficiently prepared to start.

**KEY TAKEAWAY**
The Definition of Ready is optional and not a Scrum requirement.

#### QA-101-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it called?

**PRACTICAL SCENARIO**
A team adopts an optional checklist requiring understood scope and dependencies before selecting an item.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Definition Of Ready

**CORE CONCEPT**
An optional team agreement about what must be clear or prepared before work begins.

**WHY THIS IS CORRECT**
The checklist concerns readiness to start rather than completion.

**TECHNICAL DEFINITION**
An optional team agreement on when a work item is sufficiently prepared to start.

**KEY TAKEAWAY**
The Definition of Ready is optional and not a Scrum requirement.

---

### 102. Story Points

**Origin:** Original list · **Priority:** P3 · **Module:** Agile and Processes

#### QA-102-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Story Points  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Story Points

**CORE CONCEPT**
A relative way to estimate how big a task is.

**PRACTICAL EXAMPLE**
Estimate a straightforward story as 2 and a complex one as 8.

**TECHNICAL DEFINITION**
A relative unit for estimating work size, complexity, and uncertainty.

**KEY TAKEAWAY**
Story points are team-specific and should not be treated as universal time units.

#### QA-102-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What unit is this?

**PRACTICAL SCENARIO**
A team estimates work relatively using values that reflect size, complexity, and uncertainty rather than hours.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Story Points

**CORE CONCEPT**
A relative way to estimate how big a task is.

**WHY THIS IS CORRECT**
The values express relative effort rather than elapsed time.

**TECHNICAL DEFINITION**
A relative unit for estimating work size, complexity, and uncertainty.

**KEY TAKEAWAY**
Story points are team-specific and should not be treated as universal time units.

---

### 103. Quality Gate

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-103-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Quality Gate  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Quality Gate

**CORE CONCEPT**
Quality checks that must pass before work moves forward.

**PRACTICAL EXAMPLE**
Block promotion when critical checks fail or coverage falls below an agreed threshold.

**TECHNICAL DEFINITION**
A set of quality conditions controlling whether work may proceed.

**KEY TAKEAWAY**
A gate enforces agreed criteria; passing it does not prove overall quality.

#### QA-103-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
A pipeline cannot proceed to the next stage unless defined quality conditions are satisfied.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Quality Gate

**CORE CONCEPT**
Quality checks that must pass before work moves forward.

**WHY THIS IS CORRECT**
The conditions control whether work can move forward.

**TECHNICAL DEFINITION**
A set of quality conditions controlling whether work may proceed.

**KEY TAKEAWAY**
A gate enforces agreed criteria; passing it does not prove overall quality.

---

### 104. Shift-left

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-104-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Shift-left  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Shift-left

**CORE CONCEPT**
Testing and preventing problems earlier.

**PRACTICAL EXAMPLE**
Review requirements and run component checks before features reach system testing.

**TECHNICAL DEFINITION**
An approach that moves testing and quality activities earlier in development.

**KEY TAKEAWAY**
Shift-left complements later testing; it does not eliminate it.

#### QA-104-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What approach is this?

**PRACTICAL SCENARIO**
A team moves defect prevention and testing activities earlier in development to shorten feedback loops.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Shift-left

**CORE CONCEPT**
Testing and preventing problems earlier.

**WHY THIS IS CORRECT**
Quality activities are performed earlier rather than postponed.

**TECHNICAL DEFINITION**
An approach that moves testing and quality activities earlier in development.

**KEY TAKEAWAY**
Shift-left complements later testing; it does not eliminate it.

---

### 105. Shift-right

**Origin:** Original list · **Priority:** P3 · **Module:** Agile and Processes

#### QA-105-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Shift-right  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Shift-right

**CORE CONCEPT**
Learning about quality from software running after release.

**PRACTICAL EXAMPLE**
Use production telemetry and controlled rollouts to learn about real behavior.

**TECHNICAL DEFINITION**
An approach that gathers quality evidence later in the lifecycle, including operation.

**KEY TAKEAWAY**
Shift-right complements pre-release checks; use appropriate safeguards in production.

#### QA-105-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
After release, a team evaluates operational signals and user feedback to improve its understanding of quality.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Shift-right

**CORE CONCEPT**
Learning about quality from software running after release.

**WHY THIS IS CORRECT**
Quality evidence is gathered during operation.

**TECHNICAL DEFINITION**
An approach that gathers quality evidence later in the lifecycle, including operation.

**KEY TAKEAWAY**
Shift-right complements pre-release checks; use appropriate safeguards in production.

---

### 106. Triage

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-106-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Triage  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Triage

**CORE CONCEPT**
Reviewing issues to decide what they are and how to handle them.

**PRACTICAL EXAMPLE**
Review new defect tickets to classify duplicates and assign next actions.

**TECHNICAL DEFINITION**
The process of reviewing issues and deciding their classification and disposition.

**KEY TAKEAWAY**
Triage is a decision process, not the same as fixing defects.

#### QA-106-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this process?

**PRACTICAL SCENARIO**
QA, developers, and product representatives examine incoming issues, assess impact, and decide whether to fix, defer, or close them.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Triage

**CORE CONCEPT**
Reviewing issues to decide what they are and how to handle them.

**WHY THIS IS CORRECT**
The team classifies and determines the disposition of issues.

**TECHNICAL DEFINITION**
The process of reviewing issues and deciding their classification and disposition.

**KEY TAKEAWAY**
Triage is a decision process, not the same as fixing defects.

---

### 107. Defect Lifecycle

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-107-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Defect Lifecycle  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Defect Lifecycle

**CORE CONCEPT**
The stages a reported defect goes through.

**PRACTICAL EXAMPLE**
Move a report through Open, In Progress, Fixed, Verified, and Closed.

**TECHNICAL DEFINITION**
The states and transitions a defect follows from discovery to disposition or closure.

**KEY TAKEAWAY**
Status names and transitions vary between organizations.

#### QA-107-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this workflow called?

**PRACTICAL SCENARIO**
A team defines the permitted states and transitions for defects from discovery through resolution.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Defect Lifecycle

**CORE CONCEPT**
The stages a reported defect goes through.

**WHY THIS IS CORRECT**
It describes the complete path a defect report may follow.

**TECHNICAL DEFINITION**
The states and transitions a defect follows from discovery to disposition or closure.

**KEY TAKEAWAY**
Status names and transitions vary between organizations.

---

### 108. Defect Density

**Origin:** Original list · **Priority:** P3 · **Module:** Agile and Processes

#### QA-108-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Defect Density  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Defect Density

**CORE CONCEPT**
How many defects exist per unit of software size.

**PRACTICAL EXAMPLE**
Compare reported defects per thousand lines of code across comparable modules.

**TECHNICAL DEFINITION**
The number of defects relative to a defined measure of product size.

**KEY TAKEAWAY**
Comparisons require consistent counting rules and size measures.

#### QA-108-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which metric is being calculated?

**PRACTICAL SCENARIO**
A team reports 12 defects per 1,000 lines of code.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Defect Density

**CORE CONCEPT**
How many defects exist per unit of software size.

**WHY THIS IS CORRECT**
The defect count is normalized by a measure of software size.

**TECHNICAL DEFINITION**
The number of defects relative to a defined measure of product size.

**KEY TAKEAWAY**
Comparisons require consistent counting rules and size measures.

---

### 109. Pass Rate

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-109-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Pass Rate  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Pass Rate

**CORE CONCEPT**
The proportion of tests that pass, calculated using an explicitly defined denominator.

**PRACTICAL EXAMPLE**
Report 45 passed checks out of 50 executed checks as 90%.

**TECHNICAL DEFINITION**
The proportion of tests that pass within a defined denominator.

**KEY TAKEAWAY**
State how skipped, blocked, and unexecuted tests are treated in the denominator.

#### QA-109-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which metric is this?

**PRACTICAL SCENARIO**
A report divides the number of successful tests by an explicitly defined set of executed tests.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Pass Rate

**CORE CONCEPT**
The proportion of tests that pass, calculated using an explicitly defined denominator.

**WHY THIS IS CORRECT**
It expresses the proportion of passing tests.

**TECHNICAL DEFINITION**
The proportion of tests that pass within a defined denominator.

**KEY TAKEAWAY**
State how skipped, blocked, and unexecuted tests are treated in the denominator.

---

### 110. Test Cycle

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-110-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Test Cycle  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Cycle

**CORE CONCEPT**
A planned round of testing work.

**PRACTICAL EXAMPLE**
Plan a week of regression testing for a release candidate.

**TECHNICAL DEFINITION**
A planned round of testing with a defined scope and period.

**KEY TAKEAWAY**
A cycle can contain multiple individual test runs.

#### QA-110-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this round called?

**PRACTICAL SCENARIO**
QA schedules a defined round of testing with a scope, dates, and cases for the upcoming release.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Cycle

**CORE CONCEPT**
A planned round of testing work.

**WHY THIS IS CORRECT**
It groups testing work within an agreed scope and period.

**TECHNICAL DEFINITION**
A planned round of testing with a defined scope and period.

**KEY TAKEAWAY**
A cycle can contain multiple individual test runs.

---

### 111. Test Run

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-111-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Test Run  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Run

**CORE CONCEPT**
One recorded execution of a test or group of tests.

**PRACTICAL EXAMPLE**
Execute a checkout suite against build 42 and save the results.

**TECHNICAL DEFINITION**
A specific execution instance of one or more test cases and its recorded results.

**KEY TAKEAWAY**
A suite defines the tests; a run records one execution.

#### QA-111-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that execution instance?

**PRACTICAL SCENARIO**
A tool records one execution of 30 cases with their outcomes, build, and timestamps.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Run

**CORE CONCEPT**
One recorded execution of a test or group of tests.

**WHY THIS IS CORRECT**
The record represents a particular execution, not merely the case collection.

**TECHNICAL DEFINITION**
A specific execution instance of one or more test cases and its recorded results.

**KEY TAKEAWAY**
A suite defines the tests; a run records one execution.

---

### 112. Test Case Management

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-112-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Test Case Management  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Case Management

**CORE CONCEPT**
Keeping test cases and results organized and up to date.

**PRACTICAL EXAMPLE**
Maintain case IDs, versions, requirement links, and execution history in a shared tool.

**TECHNICAL DEFINITION**
Organizing, maintaining, and tracking test cases and their related execution records.

**KEY TAKEAWAY**
Good case management keeps tests traceable and useful over time.

#### QA-112-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What ongoing practice is this?

**PRACTICAL SCENARIO**
QA organizes cases, updates outdated steps, and tracks their results across releases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Case Management

**CORE CONCEPT**
Keeping test cases and results organized and up to date.

**WHY THIS IS CORRECT**
The work maintains testing assets and their records.

**TECHNICAL DEFINITION**
Organizing, maintaining, and tracking test cases and their related execution records.

**KEY TAKEAWAY**
Good case management keeps tests traceable and useful over time.

---

### 113. Bug Bash

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-113-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Bug Bash  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Bug Bash

**CORE CONCEPT**
A group session to find software problems together.

**PRACTICAL EXAMPLE**
Invite developers and designers to explore a release for one hour and report issues.

**TECHNICAL DEFINITION**
A collaborative, time-limited testing event focused on finding issues.

**KEY TAKEAWAY**
A bug bash supplements planned testing; it is not a substitute for coverage.

#### QA-113-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this collaborative event called?

**PRACTICAL SCENARIO**
A cross-functional group sets aside a short session to investigate a feature and share defects.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Bug Bash

**CORE CONCEPT**
A group session to find software problems together.

**WHY THIS IS CORRECT**
Participants collectively focus on finding problems within a limited period.

**TECHNICAL DEFINITION**
A collaborative, time-limited testing event focused on finding issues.

**KEY TAKEAWAY**
A bug bash supplements planned testing; it is not a substitute for coverage.

---

### 114. Release Candidate

**Origin:** Original list · **Priority:** P2 · **Module:** Agile and Processes

#### QA-114-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Release Candidate  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Release Candidate

**CORE CONCEPT**
A version that may become the final release.

**PRACTICAL EXAMPLE**
Mark version 2.0-rc1 for final checks before general availability.

**TECHNICAL DEFINITION**
A software version considered a candidate for release if required checks succeed.

**KEY TAKEAWAY**
A release candidate can still be rejected or replaced.

#### QA-114-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it called?

**PRACTICAL SCENARIO**
A team labels a build as a possible final release, provided remaining validation succeeds.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Release Candidate

**CORE CONCEPT**
A version that may become the final release.

**WHY THIS IS CORRECT**
It is a candidate for release rather than an already approved final version.

**TECHNICAL DEFINITION**
A software version considered a candidate for release if required checks succeed.

**KEY TAKEAWAY**
A release candidate can still be rejected or replaced.

---

### 115. Risk Assessment

**Origin:** Original list · **Priority:** P1 · **Module:** Agile and Processes

#### QA-115-A · Conceptual understanding

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Software testing  
**Category:** PROCESS / AGILE CONCEPT  
**Term:** Risk Assessment  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Risk Assessment

**CORE CONCEPT**
Finding risks and judging how serious they are.

**PRACTICAL EXAMPLE**
Identify payment failures, estimate likelihood and impact, and rank them.

**TECHNICAL DEFINITION**
Identifying, analyzing, and evaluating risks to support decisions.

**KEY TAKEAWAY**
Assessment informs prioritization; risk-based testing acts on those priorities.

#### QA-115-B · Practical application

**FRONT**

**Header:** Agile and Processes  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What process is this?

**PRACTICAL SCENARIO**
Before planning testing, QA evaluates potential threats to product quality and project goals.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Risk Assessment

**CORE CONCEPT**
Finding risks and judging how serious they are.

**WHY THIS IS CORRECT**
Risks are identified and evaluated to support decisions.

**TECHNICAL DEFINITION**
Identifying, analyzing, and evaluating risks to support decisions.

**KEY TAKEAWAY**
Assessment informs prioritization; risk-based testing acts on those priorities.

---

## Test Automation

### 116. Test Automation

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-116-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Test Automation  
**Question:** What is Test Automation?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Automation

**CORE CONCEPT**
Using software to perform testing tasks automatically.

**PRACTICAL EXAMPLE**
Use a script to run repetitive login checks and compare results.

**TECHNICAL DEFINITION**
The use of software to perform or support testing activities automatically.

**KEY TAKEAWAY**
Automating checks does not remove the need for human judgment and exploration.

#### QA-116-B · Practical application

**FRONT**

**Header:** Software Testing  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What practice is this?

**PRACTICAL SCENARIO**
A team uses software to execute checks, prepare data, and report outcomes without manually repeating every action.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Automation

**CORE CONCEPT**
Using software to perform testing tasks automatically.

**WHY THIS IS CORRECT**
Testing tasks are performed or supported automatically.

**TECHNICAL DEFINITION**
The use of software to perform or support testing activities automatically.

**KEY TAKEAWAY**
Automating checks does not remove the need for human judgment and exploration.

---

### 117. Automation Framework

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-117-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Automation Framework  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Automation Framework

**CORE CONCEPT**
A reusable structure that helps teams build and maintain automated tests.

**PRACTICAL EXAMPLE**
Build a shared structure for configuration, fixtures, reporting, and test helpers.

**TECHNICAL DEFINITION**
A reusable structure of libraries, conventions, and utilities supporting automated testing.

**KEY TAKEAWAY**
A framework should reduce duplication without adding unnecessary complexity.

#### QA-117-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What structure is this?

**PRACTICAL SCENARIO**
QA standardizes reusable libraries and conventions so automated tests are easier to create and maintain.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Automation Framework

**CORE CONCEPT**
A reusable structure that helps teams build and maintain automated tests.

**WHY THIS IS CORRECT**
It provides common infrastructure and patterns for automated testing.

**TECHNICAL DEFINITION**
A reusable structure of libraries, conventions, and utilities supporting automated testing.

**KEY TAKEAWAY**
A framework should reduce duplication without adding unnecessary complexity.

---

### 118. Selenium

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-118-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** Selenium  
**Question:** What is Selenium?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Selenium

**CORE CONCEPT**
Tools for controlling web browsers in automated tests.

**PRACTICAL EXAMPLE**
Use WebDriver to automate a browser login in Java.

**TECHNICAL DEFINITION**
A suite of tools for web browser automation, including WebDriver.

**KEY TAKEAWAY**
Selenium automates browsers; a separate test runner can organize assertions and results.

#### QA-118-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which tool is it?

**PRACTICAL SCENARIO**
A team chooses the browser automation suite known for WebDriver and browser-specific drivers.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Selenium

**CORE CONCEPT**
Tools for controlling web browsers in automated tests.

**WHY THIS IS CORRECT**
WebDriver is a defining part of the Selenium ecosystem.

**TECHNICAL DEFINITION**
A suite of tools for web browser automation, including WebDriver.

**KEY TAKEAWAY**
Selenium automates browsers; a separate test runner can organize assertions and results.

---

### 119. Cypress

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-119-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** Cypress  
**Question:** What is Cypress?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Cypress

**CORE CONCEPT**
A tool for testing web applications with JavaScript.

**PRACTICAL EXAMPLE**
Write a web component test with `cy.get()` and `cy.intercept()`.

**TECHNICAL DEFINITION**
A JavaScript-based tool for web end-to-end and component testing.

**KEY TAKEAWAY**
Cypress supports both web end-to-end and component testing.

#### QA-119-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which tool is being used?

**PRACTICAL SCENARIO**
A JavaScript test uses the `cy` command chain and intercepts a network request.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Cypress

**CORE CONCEPT**
A tool for testing web applications with JavaScript.

**WHY THIS IS CORRECT**
The command API is characteristic of Cypress.

**TECHNICAL DEFINITION**
A JavaScript-based tool for web end-to-end and component testing.

**KEY TAKEAWAY**
Cypress supports both web end-to-end and component testing.

---

### 120. Playwright

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-120-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** Playwright  
**Question:** What is Playwright?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Playwright

**CORE CONCEPT**
A tool for automating tests in several browser engines.

**PRACTICAL EXAMPLE**
Run checkout checks in Chromium, Firefox, and WebKit with one test project.

**TECHNICAL DEFINITION**
A browser automation library and testing toolkit supporting Chromium, Firefox, and WebKit.

**KEY TAKEAWAY**
Use stable user-facing locators and built-in waiting rather than fixed sleeps.

#### QA-120-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which tool is it?

**PRACTICAL SCENARIO**
A team uses `page.getByRole()` and isolated browser contexts in a tool supporting three major browser engines.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Playwright

**CORE CONCEPT**
A tool for automating tests in several browser engines.

**WHY THIS IS CORRECT**
These APIs and engine support are characteristic of Playwright.

**TECHNICAL DEFINITION**
A browser automation library and testing toolkit supporting Chromium, Firefox, and WebKit.

**KEY TAKEAWAY**
Use stable user-facing locators and built-in waiting rather than fixed sleeps.

---

### 121. Appium

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-121-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** Appium  
**Question:** What is Appium?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Appium

**CORE CONCEPT**
A tool for automating mobile app interfaces.

**PRACTICAL EXAMPLE**
Automate an iOS app using an XCUITest driver.

**TECHNICAL DEFINITION**
A driver-based automation platform commonly used for mobile application interfaces.

**KEY TAKEAWAY**
Appium requires the relevant platform drivers and device setup.

#### QA-121-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which automation platform is this?

**PRACTICAL SCENARIO**
QA uses a driver-based tool to control native Android and iOS app interfaces.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Appium

**CORE CONCEPT**
A tool for automating mobile app interfaces.

**WHY THIS IS CORRECT**
Mobile UI automation through platform drivers is a central Appium use case.

**TECHNICAL DEFINITION**
A driver-based automation platform commonly used for mobile application interfaces.

**KEY TAKEAWAY**
Appium requires the relevant platform drivers and device setup.

---

### 122. JUnit

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-122-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** JUnit  
**Question:** What is JUnit?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** JUnit

**CORE CONCEPT**
A framework for writing and running tests in Java.

**PRACTICAL EXAMPLE**
Write a Java test using JUnit Jupiter's `@Test` annotation.

**TECHNICAL DEFINITION**
A testing framework for Java and JVM applications.

**KEY TAKEAWAY**
JUnit organizes tests and assertions; it is not a browser automation tool.

#### QA-122-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which framework is this?

**PRACTICAL SCENARIO**
A Java project uses the Jupiter test engine, annotated test methods, and assertion APIs to run JVM tests.

**Instruction:** Identify the correct term.

**BACK**

**Term:** JUnit

**CORE CONCEPT**
A framework for writing and running tests in Java.

**WHY THIS IS CORRECT**
The Jupiter API identifies JUnit.

**TECHNICAL DEFINITION**
A testing framework for Java and JVM applications.

**KEY TAKEAWAY**
JUnit organizes tests and assertions; it is not a browser automation tool.

---

### 123. TestNG

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-123-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** TestNG  
**Question:** What is TestNG?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** TestNG

**CORE CONCEPT**
A Java framework for organizing and running tests.

**PRACTICAL EXAMPLE**
Group Java tests and configure them using `testng.xml`.

**TECHNICAL DEFINITION**
A Java testing framework supporting grouping, configuration, parameterization, and test dependencies.

**KEY TAKEAWAY**
TestNG and JUnit are test frameworks, not UI drivers.

#### QA-123-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which framework is best known for these features?

**PRACTICAL SCENARIO**
A Java project uses XML-defined suites, named test groups, and dependencies between test methods.

**Instruction:** Identify the correct term.

**BACK**

**Term:** TestNG

**CORE CONCEPT**
A Java framework for organizing and running tests.

**WHY THIS IS CORRECT**
XML suite configuration, named groups, and explicit method dependencies are characteristic features of TestNG.

**TECHNICAL DEFINITION**
A Java testing framework supporting grouping, configuration, parameterization, and test dependencies.

**KEY TAKEAWAY**
TestNG and JUnit are test frameworks, not UI drivers.

---

### 124. pytest

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-124-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Testing tools and frameworks  
**Category:** AUTOMATION TOOL  
**Term:** pytest  
**Question:** What is pytest?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** pytest

**CORE CONCEPT**
A framework for writing and running Python tests.

**PRACTICAL EXAMPLE**
Use `@pytest.fixture` to prepare a Python test database.

**TECHNICAL DEFINITION**
A Python testing framework supporting test discovery, fixtures, and parameterization.

**KEY TAKEAWAY**
pytest supports reusable fixtures and parameterized cases without UI-specific tooling.

#### QA-124-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which framework is this?

**PRACTICAL SCENARIO**
A Python project discovers test functions by naming convention, injects fixtures by function argument, and supports parameterized cases through decorators.

**Instruction:** Identify the correct term.

**BACK**

**Term:** pytest

**CORE CONCEPT**
A framework for writing and running Python tests.

**WHY THIS IS CORRECT**
Function-based discovery, injected fixtures, and decorator-based parameterization are characteristic of pytest.

**TECHNICAL DEFINITION**
A Python testing framework supporting test discovery, fixtures, and parameterization.

**KEY TAKEAWAY**
pytest supports reusable fixtures and parameterized cases without UI-specific tooling.

---

### 125. CI/CD

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-125-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** CI/CD  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** CI/CD

**CORE CONCEPT**
Continuous integration and continuous delivery or deployment (CI/CD) combine frequent integration with automated validation and delivery workflows.

**PRACTICAL EXAMPLE**
Integrate code frequently, run automated checks, and keep validated builds ready to ship.

**TECHNICAL DEFINITION**
Practices for frequent integration and automated delivery or deployment of validated changes.

**KEY TAKEAWAY**
CD can mean continuous delivery or continuous deployment; distinguish them.

#### QA-125-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What umbrella practice is this?

**PRACTICAL SCENARIO**
A team combines frequent code integration with automated workflows that validate and prepare or deploy software.

**Instruction:** Identify the correct term.

**BACK**

**Term:** CI/CD

**CORE CONCEPT**
Continuous integration and continuous delivery or deployment (CI/CD) combine frequent integration with automated validation and delivery workflows.

**WHY THIS IS CORRECT**
The workflow combines continuous integration with delivery or deployment.

**TECHNICAL DEFINITION**
Practices for frequent integration and automated delivery or deployment of validated changes.

**KEY TAKEAWAY**
CD can mean continuous delivery or continuous deployment; distinguish them.

---

### 126. Pipeline

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-126-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Pipeline  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Pipeline

**CORE CONCEPT**
A series of automated jobs for building and checking software.

**PRACTICAL EXAMPLE**
Run checkout, build, test, and deploy jobs in an automated workflow.

**TECHNICAL DEFINITION**
An automated workflow of jobs for building, testing, and delivering software.

**KEY TAKEAWAY**
A pipeline implements workflow; CI/CD describes broader practices.

#### QA-126-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this workflow called?

**PRACTICAL SCENARIO**
A change triggers a sequence of configured jobs, with later jobs depending on earlier results.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Pipeline

**CORE CONCEPT**
A series of automated jobs for building and checking software.

**WHY THIS IS CORRECT**
It orchestrates automated steps for software delivery.

**TECHNICAL DEFINITION**
An automated workflow of jobs for building, testing, and delivering software.

**KEY TAKEAWAY**
A pipeline implements workflow; CI/CD describes broader practices.

---

### 127. Build

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-127-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Build  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Build

**CORE CONCEPT**
Creating a runnable version of software, or that version itself.

**PRACTICAL EXAMPLE**
Compile source code and package a runnable application version.

**TECHNICAL DEFINITION**
The process of producing executable or distributable software, or its resulting version.

**KEY TAKEAWAY**
Build can refer to the process or its resulting version.

#### QA-127-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this output commonly called?

**PRACTICAL SCENARIO**
After a commit, the system produces a new installable software version for QA.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Build

**CORE CONCEPT**
Creating a runnable version of software, or that version itself.

**WHY THIS IS CORRECT**
It is the result of producing runnable or distributable software.

**TECHNICAL DEFINITION**
The process of producing executable or distributable software, or its resulting version.

**KEY TAKEAWAY**
Build can refer to the process or its resulting version.

---

### 128. Artifact

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-128-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Artifact  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Artifact

**CORE CONCEPT**
A file or output created by a process.

**PRACTICAL EXAMPLE**
Retain a test report and a packaged application after pipeline execution.

**TECHNICAL DEFINITION**
An output file or work product produced and retained by a process.

**KEY TAKEAWAY**
Artifacts support traceability and reuse across workflow stages.

#### QA-128-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these retained outputs called?

**PRACTICAL SCENARIO**
A CI job saves a coverage report and binary so later jobs can retrieve them.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Artifact

**CORE CONCEPT**
A file or output created by a process.

**WHY THIS IS CORRECT**
They are files produced and retained by a process.

**TECHNICAL DEFINITION**
An output file or work product produced and retained by a process.

**KEY TAKEAWAY**
Artifacts support traceability and reuse across workflow stages.

---

### 129. Headless Browser

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-129-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Headless Browser  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Headless Browser

**CORE CONCEPT**
A browser that runs without showing its window.

**PRACTICAL EXAMPLE**
Run a browser on a CI server without opening a visible window.

**TECHNICAL DEFINITION**
A browser running without a conventional visible graphical interface.

**KEY TAKEAWAY**
Headless execution still uses a browser engine; it is not an API-only test.

#### QA-129-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mode is the browser using?

**PRACTICAL SCENARIO**
An automated web check renders and interacts with a page without displaying a normal browser window.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Headless Browser

**CORE CONCEPT**
A browser that runs without showing its window.

**WHY THIS IS CORRECT**
It operates without a conventional visible graphical interface.

**TECHNICAL DEFINITION**
A browser running without a conventional visible graphical interface.

**KEY TAKEAWAY**
Headless execution still uses a browser engine; it is not an API-only test.

---

### 130. Locator

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-130-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Locator  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Locator

**CORE CONCEPT**
A way to find an element for a test.

**PRACTICAL EXAMPLE**
Use a Playwright locator that finds a button by its accessible name.

**TECHNICAL DEFINITION**
A mechanism or object used to identify and interact with interface elements.

**KEY TAKEAWAY**
A locator may use a selector internally and provide additional behavior.

#### QA-130-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** In automation APIs, what is this object commonly called?

**PRACTICAL SCENARIO**
A test stores an object that can resolve a form control and perform actions on it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Locator

**CORE CONCEPT**
A way to find an element for a test.

**WHY THIS IS CORRECT**
It represents a mechanism for locating and interacting with an element.

**TECHNICAL DEFINITION**
A mechanism or object used to identify and interact with interface elements.

**KEY TAKEAWAY**
A locator may use a selector internally and provide additional behavior.

---

### 131. Selector

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-131-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Selector  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Selector

**CORE CONCEPT**
A rule that identifies an element on a page.

**PRACTICAL EXAMPLE**
Use the CSS expression `#checkout-button` to match an element.

**TECHNICAL DEFINITION**
An expression or criterion used to match elements in an interface.

**KEY TAKEAWAY**
A selector is a matching rule; a locator may wrap it with actions and waiting.

#### QA-131-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that matching expression called?

**PRACTICAL SCENARIO**
A test identifies a DOM element using a CSS expression or XPath.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Selector

**CORE CONCEPT**
A rule that identifies an element on a page.

**WHY THIS IS CORRECT**
The expression specifies which elements match a criterion.

**TECHNICAL DEFINITION**
An expression or criterion used to match elements in an interface.

**KEY TAKEAWAY**
A selector is a matching rule; a locator may wrap it with actions and waiting.

---

### 132. Assertion

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-132-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Assertion  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Assertion

**CORE CONCEPT**
A check that something is true or matches the expected result.

**PRACTICAL EXAMPLE**
Check that the checkout response status equals 201.

**TECHNICAL DEFINITION**
An explicit check that a condition or observed result meets an expectation.

**KEY TAKEAWAY**
Executing steps without assertions may not verify the intended outcome.

#### QA-132-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this check called?

**PRACTICAL SCENARIO**
A test explicitly compares the returned total with the expected value and fails if they differ.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Assertion

**CORE CONCEPT**
A check that something is true or matches the expected result.

**WHY THIS IS CORRECT**
It evaluates a condition against an expectation.

**TECHNICAL DEFINITION**
An explicit check that a condition or observed result meets an expectation.

**KEY TAKEAWAY**
Executing steps without assertions may not verify the intended outcome.

---

### 133. Test Script

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-133-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Test Script  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Script

**CORE CONCEPT**
Instructions or code that run a test.

**PRACTICAL EXAMPLE**
Write executable steps to log in and verify the dashboard.

**TECHNICAL DEFINITION**
A set of instructions, often executable code, implementing a test procedure.

**KEY TAKEAWAY**
A test case describes intent; a script implements execution.

#### QA-133-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this implementation called?

**PRACTICAL SCENARIO**
A QA engineer creates code that prepares data, performs actions, and evaluates the result of a case.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Script

**CORE CONCEPT**
Instructions or code that run a test.

**WHY THIS IS CORRECT**
The instructions implement a test procedure.

**TECHNICAL DEFINITION**
A set of instructions, often executable code, implementing a test procedure.

**KEY TAKEAWAY**
A test case describes intent; a script implements execution.

---

### 134. Page Object Model

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-134-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Page Object Model  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Page Object Model

**CORE CONCEPT**
Organizing page actions in reusable objects instead of repeating them in tests.

**PRACTICAL EXAMPLE**
Create a `LoginPage` object that encapsulates fields and login actions.

**TECHNICAL DEFINITION**
A design pattern encapsulating page elements and interactions in reusable objects.

**KEY TAKEAWAY**
Centralize UI interaction details while keeping test intent readable.

#### QA-134-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which design pattern is this?

**PRACTICAL SCENARIO**
Several UI tests reuse page-specific objects instead of duplicating selectors and interaction logic.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Page Object Model

**CORE CONCEPT**
Organizing page actions in reusable objects instead of repeating them in tests.

**WHY THIS IS CORRECT**
Page elements and interactions are encapsulated in reusable objects.

**TECHNICAL DEFINITION**
A design pattern encapsulating page elements and interactions in reusable objects.

**KEY TAKEAWAY**
Centralize UI interaction details while keeping test intent readable.

---

### 135. Data-driven Testing

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-135-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Data-driven Testing  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Data-driven Testing

**CORE CONCEPT**
Running the same test with different data.

**PRACTICAL EXAMPLE**
Run a login test with a table of valid and invalid credentials.

**TECHNICAL DEFINITION**
An approach that runs common test logic with multiple data sets and expected outcomes.

**KEY TAKEAWAY**
Parameterization reduces duplication but does not replace thoughtful data selection.

#### QA-135-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
A single test procedure executes repeatedly with different inputs and corresponding expected results from a data file.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Data-driven Testing

**CORE CONCEPT**
Running the same test with different data.

**WHY THIS IS CORRECT**
The logic stays constant while the data varies.

**TECHNICAL DEFINITION**
An approach that runs common test logic with multiple data sets and expected outcomes.

**KEY TAKEAWAY**
Parameterization reduces duplication but does not replace thoughtful data selection.

---

### 136. Keyword-driven Testing

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-136-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Keyword-driven Testing  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Keyword-driven Testing

**CORE CONCEPT**
Building tests from reusable named actions.

**PRACTICAL EXAMPLE**
Express a checkout flow using keywords such as OpenPage, EnterText, and Click.

**TECHNICAL DEFINITION**
An approach expressing tests as keywords mapped to reusable implementations.

**KEY TAKEAWAY**
Keyword-driven testing separates test intent from action implementation.

#### QA-136-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which approach is this?

**PRACTICAL SCENARIO**
A test table lists reusable named actions that a separate engine maps to implementations.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Keyword-driven Testing

**CORE CONCEPT**
Building tests from reusable named actions.

**WHY THIS IS CORRECT**
The test procedure is expressed through action keywords.

**TECHNICAL DEFINITION**
An approach expressing tests as keywords mapped to reusable implementations.

**KEY TAKEAWAY**
Keyword-driven testing separates test intent from action implementation.

---

### 137. BDD

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-137-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** BDD  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** BDD

**CORE CONCEPT**
Behavior-driven development (BDD) uses shared examples of expected behavior to guide development.

**PRACTICAL EXAMPLE**
Discuss concrete examples of discount behavior with product, QA, and developers.

**TECHNICAL DEFINITION**
A collaborative development approach using examples to specify expected behavior.

**KEY TAKEAWAY**
BDD is collaboration around behavior, not simply using Given–When–Then syntax.

#### QA-137-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which development approach is this?

**PRACTICAL SCENARIO**
Before coding, a team collaboratively specifies behavior through examples in shared domain language.

**Instruction:** Identify the correct term.

**BACK**

**Term:** BDD

**CORE CONCEPT**
Behavior-driven development (BDD) uses shared examples of expected behavior to guide development.

**WHY THIS IS CORRECT**
Shared behavioral examples guide development and understanding.

**TECHNICAL DEFINITION**
A collaborative development approach using examples to specify expected behavior.

**KEY TAKEAWAY**
BDD is collaboration around behavior, not simply using Given–When–Then syntax.

---

### 138. Gherkin

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-138-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** Gherkin  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Gherkin

**CORE CONCEPT**
A language for writing scenarios with Given, When, and Then.

**PRACTICAL EXAMPLE**
Write `Given an empty cart`, `When I add a product`, `Then the cart has one item`.

**TECHNICAL DEFINITION**
A structured language for describing features and behavioral scenarios.

**KEY TAKEAWAY**
Gherkin describes examples; a runner and step definitions can execute them.

#### QA-138-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What language is this?

**PRACTICAL SCENARIO**
A feature file uses structured Given, When, Then, and Scenario keywords.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Gherkin

**CORE CONCEPT**
A language for writing scenarios with Given, When, and Then.

**WHY THIS IS CORRECT**
Those keywords are part of the structured Gherkin language.

**TECHNICAL DEFINITION**
A structured language for describing features and behavioral scenarios.

**KEY TAKEAWAY**
Gherkin describes examples; a runner and step definitions can execute them.

---

### 139. Cucumber

**Origin:** Original list · **Priority:** P3 · **Module:** Test Automation

#### QA-139-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION TOOL  
**Term:** Cucumber  
**Question:** What is Cucumber?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Cucumber

**CORE CONCEPT**
A tool that connects Gherkin steps to executable tests.

**PRACTICAL EXAMPLE**
Connect feature-file steps to executable step definitions.

**TECHNICAL DEFINITION**
A tool that executes Gherkin scenarios through matching step definitions.

**KEY TAKEAWAY**
Cucumber is a tool; BDD is the broader collaborative practice.

#### QA-139-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which tool is commonly associated with this?

**PRACTICAL SCENARIO**
A team runs Gherkin scenarios through a tool that matches each step to automation code.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Cucumber

**CORE CONCEPT**
A tool that connects Gherkin steps to executable tests.

**WHY THIS IS CORRECT**
Executing Gherkin with step definitions is Cucumber's central purpose.

**TECHNICAL DEFINITION**
A tool that executes Gherkin scenarios through matching step definitions.

**KEY TAKEAWAY**
Cucumber is a tool; BDD is the broader collaborative practice.

---

### 140. TDD

**Origin:** Original list · **Priority:** P2 · **Module:** Test Automation

#### QA-140-A · Conceptual understanding

**FRONT**

**Header:** Test Automation  
**Subcategory:** Software testing  
**Category:** AUTOMATION / PRACTICE  
**Term:** TDD  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** TDD

**CORE CONCEPT**
Test-driven development (TDD) uses a cycle of writing a failing test, making it pass, and improving the code.

**PRACTICAL EXAMPLE**
Write a failing test for tax rounding, implement the minimum fix, then refactor.

**TECHNICAL DEFINITION**
A development practice using a failing test, minimal implementation, and refactoring cycle.

**KEY TAKEAWAY**
The cycle is about development feedback, not merely writing tests before a release.

#### QA-140-B · Practical application

**FRONT**

**Header:** Test Automation  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which practice is this?

**PRACTICAL SCENARIO**
A developer repeats a red–green–refactor cycle while implementing a new function.

**Instruction:** Identify the correct term.

**BACK**

**Term:** TDD

**CORE CONCEPT**
Test-driven development (TDD) uses a cycle of writing a failing test, making it pass, and improving the code.

**WHY THIS IS CORRECT**
A failing test drives implementation before code improvement.

**TECHNICAL DEFINITION**
A development practice using a failing test, minimal implementation, and refactoring cycle.

**KEY TAKEAWAY**
The cycle is about development feedback, not merely writing tests before a release.

---

## Test-Driven Practices and Doubles

### 141. ATDD

**Origin:** Original list · **Priority:** P2 · **Module:** Test-Driven Practices and Doubles

#### QA-141-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Software testing  
**Category:** AUTOMATION CONCEPT  
**Term:** ATDD  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** ATDD

**CORE CONCEPT**
Acceptance test-driven development (ATDD) defines acceptance tests collaboratively before implementation.

**PRACTICAL EXAMPLE**
Agree on acceptance tests for partial refunds before implementing them.

**TECHNICAL DEFINITION**
A collaborative approach defining acceptance tests before feature implementation.

**KEY TAKEAWAY**
ATDD focuses on acceptance behavior; TDD typically drives smaller implementation units.

#### QA-141-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which test-driven practice is this?

**PRACTICAL SCENARIO**
Business, developers, and QA define acceptance checks together before building a feature.

**Instruction:** Identify the correct term.

**BACK**

**Term:** ATDD

**CORE CONCEPT**
Acceptance test-driven development (ATDD) defines acceptance tests collaboratively before implementation.

**WHY THIS IS CORRECT**
Acceptance tests guide implementation and shared understanding of requirements.

**TECHNICAL DEFINITION**
A collaborative approach defining acceptance tests before feature implementation.

**KEY TAKEAWAY**
ATDD focuses on acceptance behavior; TDD typically drives smaller implementation units.

---

### 142. Mock

**Origin:** Original list · **Priority:** P3 · **Module:** Test-Driven Practices and Doubles

#### QA-142-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** TEST DOUBLE  
**Term:** Mock  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Mock

**CORE CONCEPT**
A replacement for a dependency that helps verify expected interactions, such as calls and arguments.

**PRACTICAL EXAMPLE**
Replace a mail service and verify that `send()` was called once with the correct address.

**TECHNICAL DEFINITION**
A test double configured to verify expected interactions with a dependency.

**KEY TAKEAWAY**
Mocks emphasize interaction expectations; framework terminology can vary.

#### QA-142-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type of test double is this?

**PRACTICAL SCENARIO**
A test substitute is configured with expected calls and the test verifies those interactions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Mock

**CORE CONCEPT**
A replacement for a dependency that helps verify expected interactions, such as calls and arguments.

**WHY THIS IS CORRECT**
The purpose is verifying how a dependency was used.

**TECHNICAL DEFINITION**
A test double configured to verify expected interactions with a dependency.

**KEY TAKEAWAY**
Mocks emphasize interaction expectations; framework terminology can vary.

---

### 143. Stub

**Origin:** Original list · **Priority:** P3 · **Module:** Test-Driven Practices and Doubles

#### QA-143-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** TEST DOUBLE  
**Term:** Stub  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Stub

**CORE CONCEPT**
A replacement for a dependency that returns controlled, prepared responses.

**PRACTICAL EXAMPLE**
Replace a currency service with one that always returns a predetermined exchange rate.

**TECHNICAL DEFINITION**
A test double supplying predetermined responses to calls.

**KEY TAKEAWAY**
Stubs control inputs from dependencies; mocks emphasize interaction verification.

#### QA-143-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which double is this?

**PRACTICAL SCENARIO**
A test substitutes a dependency that returns a fixed successful response without checking how often it is called.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Stub

**CORE CONCEPT**
A replacement for a dependency that returns controlled, prepared responses.

**WHY THIS IS CORRECT**
The substitute supplies controlled responses.

**TECHNICAL DEFINITION**
A test double supplying predetermined responses to calls.

**KEY TAKEAWAY**
Stubs control inputs from dependencies; mocks emphasize interaction verification.

---

### 144. Spy

**Origin:** Original list · **Priority:** P3 · **Module:** Test-Driven Practices and Doubles

#### QA-144-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** TEST DOUBLE  
**Term:** Spy  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Spy

**CORE CONCEPT**
A replacement or wrapper that records calls so tests can inspect them later.

**PRACTICAL EXAMPLE**
Wrap a notifier to record calls while allowing its real behavior to continue.

**TECHNICAL DEFINITION**
A test double or mechanism recording interactions for later inspection, possibly delegating real behavior.

**KEY TAKEAWAY**
Spies may delegate real behavior; terminology differs across libraries.

#### QA-144-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which double is this?

**PRACTICAL SCENARIO**
After exercising a service, a test inspects the recorded calls to a dependency using an interaction-recording wrapper.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Spy

**CORE CONCEPT**
A replacement or wrapper that records calls so tests can inspect them later.

**WHY THIS IS CORRECT**
The wrapper records interactions for later inspection.

**TECHNICAL DEFINITION**
A test double or mechanism recording interactions for later inspection, possibly delegating real behavior.

**KEY TAKEAWAY**
Spies may delegate real behavior; terminology differs across libraries.

---

### 145. Fake

**Origin:** Original list · **Priority:** P3 · **Module:** Test-Driven Practices and Doubles

#### QA-145-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** TEST DOUBLE  
**Term:** Fake  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Fake

**CORE CONCEPT**
A simpler, working implementation used instead of a real dependency during tests.

**PRACTICAL EXAMPLE**
Use an in-memory repository instead of a real database.

**TECHNICAL DEFINITION**
A working but simplified implementation used in place of a real dependency during tests.

**KEY TAKEAWAY**
A fake is a lightweight implementation, not just a fixed response.

#### QA-145-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which double is this?

**PRACTICAL SCENARIO**
A test uses a simplified working storage implementation that supports saving and retrieving records.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Fake

**CORE CONCEPT**
A simpler, working implementation used instead of a real dependency during tests.

**WHY THIS IS CORRECT**
The replacement has working behavior but simplifies the real dependency.

**TECHNICAL DEFINITION**
A working but simplified implementation used in place of a real dependency during tests.

**KEY TAKEAWAY**
A fake is a lightweight implementation, not just a fixed response.

---

### 146. Test Double

**Origin:** Original list · **Priority:** P3 · **Module:** Test-Driven Practices and Doubles

#### QA-146-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** TEST DOUBLE  
**Term:** Test Double  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Double

**CORE CONCEPT**
Any replacement for a real dependency in a test.

**PRACTICAL EXAMPLE**
Substitute a payment provider with a controlled implementation during a test.

**TECHNICAL DEFINITION**
A general term for a substitute used in place of a real test dependency.

**KEY TAKEAWAY**
Choose the double according to the behavior the test needs to control or observe.

#### QA-146-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it?

**PRACTICAL SCENARIO**
QA needs an umbrella term for mocks, stubs, spies, and fakes used instead of real dependencies.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Double

**CORE CONCEPT**
Any replacement for a real dependency in a test.

**WHY THIS IS CORRECT**
Each is a substitute used to make testing more controllable.

**TECHNICAL DEFINITION**
A general term for a substitute used in place of a real test dependency.

**KEY TAKEAWAY**
Choose the double according to the behavior the test needs to control or observe.

---

### 147. Fixture

**Origin:** Original list · **Priority:** P2 · **Module:** Test-Driven Practices and Doubles

#### QA-147-A · Conceptual understanding

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Test isolation and setup  
**Category:** AUTOMATION CONCEPT  
**Term:** Fixture  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Fixture

**CORE CONCEPT**
Setup that prepares a test and may clean up afterward.

**PRACTICAL EXAMPLE**
Create a test account before a case and delete it afterward.

**TECHNICAL DEFINITION**
Reusable setup or resources establishing a known test state, often with cleanup.

**KEY TAKEAWAY**
Good fixtures make tests repeatable and isolated.

#### QA-147-B · Practical application

**FRONT**

**Header:** Test-Driven Practices and Doubles  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this called?

**PRACTICAL SCENARIO**
A reusable setup function prepares a known database state and optionally cleans it up after execution.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Fixture

**CORE CONCEPT**
Setup that prepares a test and may clean up afterward.

**WHY THIS IS CORRECT**
It establishes resources and conditions needed by tests.

**TECHNICAL DEFINITION**
Reusable setup or resources establishing a known test state, often with cleanup.

**KEY TAKEAWAY**
Good fixtures make tests repeatable and isolated.

---

## API Testing and Architecture

### 148. API Testing

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-148-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** API Testing  
**Question:** What is API Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** API Testing

**CORE CONCEPT**
Checking how applications communicate through their interfaces.

**PRACTICAL EXAMPLE**
Send requests directly to a payment interface and check responses and permissions.

**TECHNICAL DEFINITION**
Testing programmatic interfaces for contract conformity, behavior, data, and quality characteristics.

**KEY TAKEAWAY**
API tests can cover more than status codes, including contracts and side effects.

#### QA-148-B · Practical application

**FRONT**

**Header:** Software Testing  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing area is this?

**PRACTICAL SCENARIO**
QA verifies a service's endpoints, status codes, data, and access control without using its UI.

**Instruction:** Identify the correct term.

**BACK**

**Term:** API Testing

**CORE CONCEPT**
Checking how applications communicate through their interfaces.

**WHY THIS IS CORRECT**
The focus is the programmatic interface and its behavior.

**TECHNICAL DEFINITION**
Testing programmatic interfaces for contract conformity, behavior, data, and quality characteristics.

**KEY TAKEAWAY**
API tests can cover more than status codes, including contracts and side effects.

---

### 149. Postman

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-149-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API TOOL  
**Term:** Postman  
**Question:** What is Postman?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Postman

**CORE CONCEPT**
A tool for sending API requests and checking responses.

**PRACTICAL EXAMPLE**
Organize API requests in collections and run checks from a workspace.

**TECHNICAL DEFINITION**
An API development and testing platform for sending requests, organizing collections, and running checks.

**KEY TAKEAWAY**
A tool sends requests; the tester must still design meaningful checks.

#### QA-149-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which widely used tool is this?

**PRACTICAL SCENARIO**
A tester uses a graphical API client with collections, environments, and pre-request scripts.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Postman

**CORE CONCEPT**
A tool for sending API requests and checking responses.

**WHY THIS IS CORRECT**
These are characteristic features of Postman.

**TECHNICAL DEFINITION**
An API development and testing platform for sending requests, organizing collections, and running checks.

**KEY TAKEAWAY**
A tool sends requests; the tester must still design meaningful checks.

---

### 150. REST API

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-150-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** REST API  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** REST API

**CORE CONCEPT**
An API that follows REST (Representational State Transfer) architectural constraints, including stateless interactions and a uniform interface.

**PRACTICAL EXAMPLE**
Use resource URLs and stateless HTTP interactions to manage orders.

**TECHNICAL DEFINITION**
An API following REST architectural constraints, including resources, uniform interfaces, and stateless interactions.

**KEY TAKEAWAY**
Not every HTTP API using JSON is necessarily RESTful.

#### QA-150-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which architectural style describes this API?

**PRACTICAL SCENARIO**
A service follows resource-oriented, stateless interactions through a uniform interface.

**Instruction:** Identify the correct term.

**BACK**

**Term:** REST API

**CORE CONCEPT**
An API that follows REST (Representational State Transfer) architectural constraints, including stateless interactions and a uniform interface.

**WHY THIS IS CORRECT**
These constraints are central to REST.

**TECHNICAL DEFINITION**
An API following REST architectural constraints, including resources, uniform interfaces, and stateless interactions.

**KEY TAKEAWAY**
Not every HTTP API using JSON is necessarily RESTful.

---

### 151. GraphQL

**Origin:** Original list · **Priority:** P3 · **Module:** API Testing and Architecture

#### QA-151-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** GraphQL  
**Question:** What is GraphQL?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** GraphQL

**CORE CONCEPT**
An API language that lets clients ask for the fields they need.

**PRACTICAL EXAMPLE**
Request only `id` and `name` from a typed user schema.

**TECHNICAL DEFINITION**
A query language and execution system for APIs based on a typed schema.

**KEY TAKEAWAY**
Check errors, authorization, and query behavior as well as HTTP status.

#### QA-151-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which API technology is this?

**PRACTICAL SCENARIO**
A client sends a query specifying the exact fields it needs, and the server resolves it against a typed schema.

**Instruction:** Identify the correct term.

**BACK**

**Term:** GraphQL

**CORE CONCEPT**
An API language that lets clients ask for the fields they need.

**WHY THIS IS CORRECT**
Field selection and schema-based execution characterize GraphQL.

**TECHNICAL DEFINITION**
A query language and execution system for APIs based on a typed schema.

**KEY TAKEAWAY**
Check errors, authorization, and query behavior as well as HTTP status.

---

### 152. Endpoint

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-152-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Endpoint  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Endpoint

**CORE CONCEPT**
A specific place where a client accesses an API operation.

**PRACTICAL EXAMPLE**
Test `GET /orders/42` as a specific API access point.

**TECHNICAL DEFINITION**
A specific API access point, often identified by an HTTP method and route.

**KEY TAKEAWAY**
A route and method often distinguish operations sharing the same URL path.

#### QA-152-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this access point called?

**PRACTICAL SCENARIO**
API documentation lists a method and route where clients can retrieve customer details.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Endpoint

**CORE CONCEPT**
A specific place where a client accesses an API operation.

**WHY THIS IS CORRECT**
It identifies where an API operation can be accessed.

**TECHNICAL DEFINITION**
A specific API access point, often identified by an HTTP method and route.

**KEY TAKEAWAY**
A route and method often distinguish operations sharing the same URL path.

---

### 153. Request

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-153-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Request  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Request

**CORE CONCEPT**
A message a client sends to a server.

**PRACTICAL EXAMPLE**
Send `POST /orders` with a JSON body and authorization header.

**TECHNICAL DEFINITION**
A message sent by a client asking a server to perform an operation or provide a resource.

**KEY TAKEAWAY**
A request goes from client to server; a response comes back.

#### QA-153-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this message?

**PRACTICAL SCENARIO**
A client sends a message containing a method, route, headers, and optional body to a server.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Request

**CORE CONCEPT**
A message a client sends to a server.

**WHY THIS IS CORRECT**
It initiates the requested operation.

**TECHNICAL DEFINITION**
A message sent by a client asking a server to perform an operation or provide a resource.

**KEY TAKEAWAY**
A request goes from client to server; a response comes back.

---

### 154. Response

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-154-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Response  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Response

**CORE CONCEPT**
A message the server sends back to the client.

**PRACTICAL EXAMPLE**
Receive status 200 with a JSON list of products.

**TECHNICAL DEFINITION**
A message returned by a server in response to a client request.

**KEY TAKEAWAY**
Check response content and behavior, not just the status code.

#### QA-154-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this message?

**PRACTICAL SCENARIO**
After a client sends a request, the server returns a status code, headers, and a body.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Response

**CORE CONCEPT**
A message the server sends back to the client.

**WHY THIS IS CORRECT**
It is the server's reply to the client.

**TECHNICAL DEFINITION**
A message returned by a server in response to a client request.

**KEY TAKEAWAY**
Check response content and behavior, not just the status code.

---

### 155. Payload

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-155-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Payload  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Payload

**CORE CONCEPT**
The main data carried in a message.

**PRACTICAL EXAMPLE**
Send an order object containing product IDs and quantities in a request body.

**TECHNICAL DEFINITION**
The application data carried by a message, distinct from protocol control information.

**KEY TAKEAWAY**
Payload refers to the carried data, not the complete HTTP message.

#### QA-155-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that data called?

**PRACTICAL SCENARIO**
A tester inspects the business data carried inside an API message, excluding protocol-control metadata.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Payload

**CORE CONCEPT**
The main data carried in a message.

**WHY THIS IS CORRECT**
It is the application content transported by the message.

**TECHNICAL DEFINITION**
The application data carried by a message, distinct from protocol control information.

**KEY TAKEAWAY**
Payload refers to the carried data, not the complete HTTP message.

---

### 156. JSON

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-156-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** JSON  
**Question:** What is JSON?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** JSON

**CORE CONCEPT**
JavaScript Object Notation (JSON) is a text format for exchanging structured data.

**PRACTICAL EXAMPLE**
Exchange an object such as `{"id":42,"active":true}`.

**TECHNICAL DEFINITION**
A text-based data interchange format supporting objects, arrays, and primitive values.

**KEY TAKEAWAY**
Valid JSON syntax does not guarantee that the data meets a schema or business rule.

#### QA-156-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which format is this?

**PRACTICAL SCENARIO**
An API returns a text representation with objects, arrays, strings, numbers, booleans, and null.

**Instruction:** Identify the correct term.

**BACK**

**Term:** JSON

**CORE CONCEPT**
JavaScript Object Notation (JSON) is a text format for exchanging structured data.

**WHY THIS IS CORRECT**
These structures and values are supported by JSON.

**TECHNICAL DEFINITION**
A text-based data interchange format supporting objects, arrays, and primitive values.

**KEY TAKEAWAY**
Valid JSON syntax does not guarantee that the data meets a schema or business rule.

---

### 157. HTTP Status Code

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-157-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** HTTP Status Code  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** HTTP Status Code

**CORE CONCEPT**
A number that tells the client what happened to an HTTP request.

**PRACTICAL EXAMPLE**
Check that successful creation returns HTTP 201.

**TECHNICAL DEFINITION**
A three-digit HTTP response code indicating the result semantics of a request.

**KEY TAKEAWAY**
A 2xx code alone does not prove correct business behavior.

#### QA-157-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this number called?

**PRACTICAL SCENARIO**
A server returns a three-digit number indicating the semantic result of an HTTP request.

**Instruction:** Identify the correct term.

**BACK**

**Term:** HTTP Status Code

**CORE CONCEPT**
A number that tells the client what happened to an HTTP request.

**WHY THIS IS CORRECT**
It communicates the response's status semantics.

**TECHNICAL DEFINITION**
A three-digit HTTP response code indicating the result semantics of a request.

**KEY TAKEAWAY**
A 2xx code alone does not prove correct business behavior.

---

### 158. Authentication

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-158-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Authentication  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Authentication

**CORE CONCEPT**
Checking who someone or something is.

**PRACTICAL EXAMPLE**
Verify a user's identity using valid credentials.

**TECHNICAL DEFINITION**
The process of verifying a claimed identity.

**KEY TAKEAWAY**
Authentication verifies identity; authorization determines allowed actions.

#### QA-158-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which security process is this?

**PRACTICAL SCENARIO**
Before granting access, a system validates a claimed identity using credentials or an identity provider.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Authentication

**CORE CONCEPT**
Checking who someone or something is.

**WHY THIS IS CORRECT**
The system is establishing who the client is.

**TECHNICAL DEFINITION**
The process of verifying a claimed identity.

**KEY TAKEAWAY**
Authentication verifies identity; authorization determines allowed actions.

---

### 159. Authorization

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-159-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Authorization  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Authorization

**CORE CONCEPT**
Checking what an identified user is allowed to do.

**PRACTICAL EXAMPLE**
Prevent a normal user from deleting an administrator's record.

**TECHNICAL DEFINITION**
Determining which resources or actions an entity is permitted to access.

**KEY TAKEAWAY**
Being authenticated does not imply permission to access every resource.

#### QA-159-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which security process determines that permission?

**PRACTICAL SCENARIO**
A logged-in customer tries to read another customer's invoice and is denied.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Authorization

**CORE CONCEPT**
Checking what an identified user is allowed to do.

**WHY THIS IS CORRECT**
The system evaluates whether the identified entity may access the resource.

**TECHNICAL DEFINITION**
Determining which resources or actions an entity is permitted to access.

**KEY TAKEAWAY**
Being authenticated does not imply permission to access every resource.

---

### 160. Token

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-160-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Token  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Token

**CORE CONCEPT**
A value that represents information or credentials, often used for access or sessions.

**PRACTICAL EXAMPLE**
Send an access credential in an `Authorization: Bearer ...` header.

**TECHNICAL DEFINITION**
A value representing information or credentials, often used to support API access or sessions.

**KEY TAKEAWAY**
Not all tokens are JWTs; avoid logging or exposing sensitive tokens.

#### QA-160-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this value?

**PRACTICAL SCENARIO**
After signing in, a client receives a value it can present on later API calls to represent access information.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Token

**CORE CONCEPT**
A value that represents information or credentials, often used for access or sessions.

**WHY THIS IS CORRECT**
It represents credentials or session-related information.

**TECHNICAL DEFINITION**
A value representing information or credentials, often used to support API access or sessions.

**KEY TAKEAWAY**
Not all tokens are JWTs; avoid logging or exposing sensitive tokens.

---

### 161. Rate Limiting

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-161-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Rate Limiting  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Rate Limiting

**CORE CONCEPT**
Limiting how many requests a client can make in a period.

**PRACTICAL EXAMPLE**
Allow up to 100 requests per minute and reject excess traffic.

**TECHNICAL DEFINITION**
A control limiting request rates according to a defined policy.

**KEY TAKEAWAY**
Test limits, recovery windows, and relevant response headers.

#### QA-161-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What control is being enforced?

**PRACTICAL SCENARIO**
A server responds with 429 when a client exceeds its permitted request frequency.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Rate Limiting

**CORE CONCEPT**
Limiting how many requests a client can make in a period.

**WHY THIS IS CORRECT**
The server limits requests according to a defined policy.

**TECHNICAL DEFINITION**
A control limiting request rates according to a defined policy.

**KEY TAKEAWAY**
Test limits, recovery windows, and relevant response headers.

---

### 162. Timeout

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-162-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Timeout  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Timeout

**CORE CONCEPT**
The maximum time to wait for an operation.

**PRACTICAL EXAMPLE**
Stop waiting when an external service has not replied within five seconds.

**TECHNICAL DEFINITION**
A time limit after which waiting for an operation is stopped.

**KEY TAKEAWAY**
A client timeout does not prove that the server stopped processing the request.

#### QA-162-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this limit called?

**PRACTICAL SCENARIO**
An API client aborts its wait after a configured maximum duration instead of waiting indefinitely.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Timeout

**CORE CONCEPT**
The maximum time to wait for an operation.

**WHY THIS IS CORRECT**
A defined time threshold controls waiting.

**TECHNICAL DEFINITION**
A time limit after which waiting for an operation is stopped.

**KEY TAKEAWAY**
A client timeout does not prove that the server stopped processing the request.

---

### 163. Retry

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-163-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Retry  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Retry

**CORE CONCEPT**
Trying an operation again after a temporary problem.

**PRACTICAL EXAMPLE**
Repeat a failed network call after a temporary connection problem.

**TECHNICAL DEFINITION**
A repeated attempt at an operation after a qualifying failure or transient condition.

**KEY TAKEAWAY**
Use bounded retries and consider whether repeating an operation is safe.

#### QA-163-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What action is this?

**PRACTICAL SCENARIO**
A client receives a transient service error and attempts the operation again according to a bounded policy.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Retry

**CORE CONCEPT**
Trying an operation again after a temporary problem.

**WHY THIS IS CORRECT**
The operation is attempted again after a qualifying failure.

**TECHNICAL DEFINITION**
A repeated attempt at an operation after a qualifying failure or transient condition.

**KEY TAKEAWAY**
Use bounded retries and consider whether repeating an operation is safe.

---

### 164. Test Pyramid

**Origin:** Original list · **Priority:** P2 · **Module:** API Testing and Architecture

#### QA-164-A · Conceptual understanding

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Software testing  
**Category:** API / TEST CONCEPT  
**Term:** Test Pyramid  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Pyramid

**CORE CONCEPT**
A heuristic for favoring many fast low-level checks and fewer expensive high-level checks.

**PRACTICAL EXAMPLE**
Maintain many fast component tests and a smaller set of UI end-to-end tests.

**TECHNICAL DEFINITION**
A heuristic model favoring many fast low-level tests and fewer high-level tests.

**KEY TAKEAWAY**
The pyramid is a heuristic; adapt the mix to risks and architecture.

#### QA-164-B · Practical application

**FRONT**

**Header:** API Testing and Architecture  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What model is this?

**PRACTICAL SCENARIO**
A team uses a model that favors numerous low-level checks and progressively fewer expensive high-level checks.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Pyramid

**CORE CONCEPT**
A heuristic for favoring many fast low-level checks and fewer expensive high-level checks.

**WHY THIS IS CORRECT**
The distribution resembles the layered test pyramid.

**TECHNICAL DEFINITION**
A heuristic model favoring many fast low-level tests and fewer high-level tests.

**KEY TAKEAWAY**
The pyramid is a heuristic; adapt the mix to risks and architecture.

---

## Version Control and Operations

### 165. Repository

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-165-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Repository  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Repository

**CORE CONCEPT**
A place where project files and their history are stored.

**PRACTICAL EXAMPLE**
Store an application, its tests, and commit history in a Git project.

**TECHNICAL DEFINITION**
A storage location for project files and their version history and metadata.

**KEY TAKEAWAY**
A repository is more than a directory of current files.

#### QA-165-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that location called?

**PRACTICAL SCENARIO**
A developer clones a location containing version-controlled project files and their history.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Repository

**CORE CONCEPT**
A place where project files and their history are stored.

**WHY THIS IS CORRECT**
It stores the project content and version-control metadata.

**TECHNICAL DEFINITION**
A storage location for project files and their version history and metadata.

**KEY TAKEAWAY**
A repository is more than a directory of current files.

---

### 166. Branch

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-166-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Branch  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Branch

**CORE CONCEPT**
A separate line of development in version control.

**PRACTICAL EXAMPLE**
Create `feature/checkout` to develop a change separately.

**TECHNICAL DEFINITION**
A movable Git reference to a line of development history.

**KEY TAKEAWAY**
Branches are lightweight references, not complete independent copies.

#### QA-166-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is it?

**PRACTICAL SCENARIO**
In Git, a movable reference tracks a separate line of development as new commits are added.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Branch

**CORE CONCEPT**
A separate line of development in version control.

**WHY THIS IS CORRECT**
It points to the current tip of a development history.

**TECHNICAL DEFINITION**
A movable Git reference to a line of development history.

**KEY TAKEAWAY**
Branches are lightweight references, not complete independent copies.

---

### 167. Commit

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-167-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Commit  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Commit

**CORE CONCEPT**
A saved snapshot of changes in version control.

**PRACTICAL EXAMPLE**
Save a snapshot of the updated login test with a descriptive message.

**TECHNICAL DEFINITION**
A recorded snapshot of version-controlled project content with associated metadata.

**KEY TAKEAWAY**
A commit records local history; pushing shares it with a remote.

#### QA-167-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the resulting record?

**PRACTICAL SCENARIO**
A developer records staged file changes in Git with a message and author information.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Commit

**CORE CONCEPT**
A saved snapshot of changes in version control.

**WHY THIS IS CORRECT**
It captures a versioned snapshot with metadata.

**TECHNICAL DEFINITION**
A recorded snapshot of version-controlled project content with associated metadata.

**KEY TAKEAWAY**
A commit records local history; pushing shares it with a remote.

---

### 168. Merge

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-168-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Merge  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Merge

**CORE CONCEPT**
Combining work from different branches.

**PRACTICAL EXAMPLE**
Integrate changes from a completed feature branch into the main branch.

**TECHNICAL DEFINITION**
Combining development histories, potentially through a merge commit or fast-forward.

**KEY TAKEAWAY**
A merge may be a fast-forward or produce a merge commit.

#### QA-168-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What operation is this?

**PRACTICAL SCENARIO**
Git combines two development histories into one target history, resolving conflicts if necessary.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Merge

**CORE CONCEPT**
Combining work from different branches.

**WHY THIS IS CORRECT**
The operation integrates development histories.

**TECHNICAL DEFINITION**
Combining development histories, potentially through a merge commit or fast-forward.

**KEY TAKEAWAY**
A merge may be a fast-forward or produce a merge commit.

---

### 169. Pull Request

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-169-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Pull Request  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Pull Request

**CORE CONCEPT**
A request to review and merge proposed code changes.

**PRACTICAL EXAMPLE**
Open a proposal on GitHub to review changes to automated tests before integration.

**TECHNICAL DEFINITION**
A collaboration request proposing review and integration of changes into a target branch.

**KEY TAKEAWAY**
A pull request is a collaboration mechanism, not a Git commit or merge itself.

#### QA-169-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this request called?

**PRACTICAL SCENARIO**
A contributor requests feedback and approval of proposed changes to a target branch through a hosting platform.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Pull Request

**CORE CONCEPT**
A request to review and merge proposed code changes.

**WHY THIS IS CORRECT**
It supports review and possible integration of changes.

**TECHNICAL DEFINITION**
A collaboration request proposing review and integration of changes into a target branch.

**KEY TAKEAWAY**
A pull request is a collaboration mechanism, not a Git commit or merge itself.

---

### 170. Code Review

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-170-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Code Review  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Code Review

**CORE CONCEPT**
Reviewing code to find problems and improve it.

**PRACTICAL EXAMPLE**
Inspect a proposed test change for missing assertions and fragile selectors.

**TECHNICAL DEFINITION**
Examination of code to identify issues and improve maintainability and quality.

**KEY TAKEAWAY**
Code review is a form of static evaluation that complements dynamic tests.

#### QA-170-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What activity is this?

**PRACTICAL SCENARIO**
A teammate examines source changes for defects, clarity, maintainability, and adherence to standards before approval.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Code Review

**CORE CONCEPT**
Reviewing code to find problems and improve it.

**WHY THIS IS CORRECT**
The work evaluates code without requiring its execution.

**TECHNICAL DEFINITION**
Examination of code to identify issues and improve maintainability and quality.

**KEY TAKEAWAY**
Code review is a form of static evaluation that complements dynamic tests.

---

### 171. Staging Environment

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-171-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Staging Environment  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Staging Environment

**CORE CONCEPT**
An environment like production used before a release.

**PRACTICAL EXAMPLE**
Validate a release against a production-like database and service configuration.

**TECHNICAL DEFINITION**
A pre-production environment intended to resemble production for release validation.

**KEY TAKEAWAY**
Staging resembles production but may differ in data, traffic, and integrations.

#### QA-171-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What environment is this?

**PRACTICAL SCENARIO**
Before deploying to live users, QA validates a candidate in an environment intended to resemble the live system.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Staging Environment

**CORE CONCEPT**
An environment like production used before a release.

**WHY THIS IS CORRECT**
It supports pre-production validation under realistic conditions.

**TECHNICAL DEFINITION**
A pre-production environment intended to resemble production for release validation.

**KEY TAKEAWAY**
Staging resembles production but may differ in data, traffic, and integrations.

---

### 172. Production

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-172-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Production  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Production

**CORE CONCEPT**
The live environment used for real work.

**PRACTICAL EXAMPLE**
Monitor a live shopping site serving real customers.

**TECHNICAL DEFINITION**
The environment in which software is used for actual operations.

**KEY TAKEAWAY**
Testing in production requires controlled safeguards and protection of real users.

#### QA-172-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which environment is it running in?

**PRACTICAL SCENARIO**
An application processes actual customer orders rather than simulated test transactions.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Production

**CORE CONCEPT**
The live environment used for real work.

**WHY THIS IS CORRECT**
The environment supports real business operations.

**TECHNICAL DEFINITION**
The environment in which software is used for actual operations.

**KEY TAKEAWAY**
Testing in production requires controlled safeguards and protection of real users.

---

### 173. Deployment

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-173-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Deployment  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Deployment

**CORE CONCEPT**
Putting a software version into an environment where it can run.

**PRACTICAL EXAMPLE**
Install a new application build on the staging server.

**TECHNICAL DEFINITION**
The process of installing or updating a software version in a target environment.

**KEY TAKEAWAY**
Deployment installs software; release makes it available to users.

#### QA-173-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What activity has occurred?

**PRACTICAL SCENARIO**
A pipeline installs version 3.1 in a target environment while its new feature remains hidden behind a flag.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Deployment

**CORE CONCEPT**
Putting a software version into an environment where it can run.

**WHY THIS IS CORRECT**
The software version was installed even though users cannot yet access the feature.

**TECHNICAL DEFINITION**
The process of installing or updating a software version in a target environment.

**KEY TAKEAWAY**
Deployment installs software; release makes it available to users.

---

### 174. Rollback

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-174-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Rollback  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Rollback

**CORE CONCEPT**
Going back to an earlier version after a problem.

**PRACTICAL EXAMPLE**
Restore the previous stable version after a failed deployment.

**TECHNICAL DEFINITION**
Returning to a previous known version or state after a problematic change.

**KEY TAKEAWAY**
Plan data and configuration recovery as well as application version recovery.

#### QA-174-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What action is this?

**PRACTICAL SCENARIO**
A new version causes elevated errors, so operations returns the system to its earlier known state.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Rollback

**CORE CONCEPT**
Going back to an earlier version after a problem.

**WHY THIS IS CORRECT**
The change is reversed by restoring a prior state or version.

**TECHNICAL DEFINITION**
Returning to a previous known version or state after a problematic change.

**KEY TAKEAWAY**
Plan data and configuration recovery as well as application version recovery.

---

### 175. Hotfix

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-175-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Hotfix  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Hotfix

**CORE CONCEPT**
A quick urgent fix for a serious software problem.

**PRACTICAL EXAMPLE**
Deliver an urgent patch for a checkout-blocking defect.

**TECHNICAL DEFINITION**
An urgent software change addressing a critical or time-sensitive issue.

**KEY TAKEAWAY**
An urgent fix still requires appropriate validation and regression checks.

#### QA-175-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the change commonly called?

**PRACTICAL SCENARIO**
A severe live issue requires an immediate targeted software change outside the normal delivery schedule.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Hotfix

**CORE CONCEPT**
A quick urgent fix for a serious software problem.

**WHY THIS IS CORRECT**
The repair is urgent and addresses a time-sensitive issue.

**TECHNICAL DEFINITION**
An urgent software change addressing a critical or time-sensitive issue.

**KEY TAKEAWAY**
An urgent fix still requires appropriate validation and regression checks.

---

### 176. Release

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-176-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Release  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Release

**CORE CONCEPT**
Making software available to its users.

**PRACTICAL EXAMPLE**
Enable a previously deployed feature for its intended customer group.

**TECHNICAL DEFINITION**
Making a software version or feature available to its intended audience, or the delivered version.

**KEY TAKEAWAY**
Release and deployment can occur at different times.

#### QA-176-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What event has occurred?

**PRACTICAL SCENARIO**
A feature has already been deployed, but the team now makes it accessible to users.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Release

**CORE CONCEPT**
Making software available to its users.

**WHY THIS IS CORRECT**
The feature becomes available to its intended audience.

**TECHNICAL DEFINITION**
Making a software version or feature available to its intended audience, or the delivered version.

**KEY TAKEAWAY**
Release and deployment can occur at different times.

---

### 177. Version Control

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-177-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Version Control  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Version Control

**CORE CONCEPT**
Keeping track of changes to files over time.

**PRACTICAL EXAMPLE**
Track file changes and restore an earlier version of a test script.

**TECHNICAL DEFINITION**
Management of file change history to track, compare, and integrate versions.

**KEY TAKEAWAY**
Git is a tool implementing version control.

#### QA-177-B · Practical application

**FRONT**

**Header:** Software Testing  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What practice is this?

**PRACTICAL SCENARIO**
A team uses a system to record, compare, and combine file histories across contributors.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Version Control

**CORE CONCEPT**
Keeping track of changes to files over time.

**WHY THIS IS CORRECT**
It manages changes to work products over time.

**TECHNICAL DEFINITION**
Management of file change history to track, compare, and integrate versions.

**KEY TAKEAWAY**
Git is a tool implementing version control.

---

### 178. Environment Variables

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-178-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Environment Variables  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Environment Variables

**CORE CONCEPT**
Settings passed to a program through its environment.

**PRACTICAL EXAMPLE**
Configure `API_BASE_URL` differently in test and staging.

**TECHNICAL DEFINITION**
Named values supplied through a process environment to configure execution.

**KEY TAKEAWAY**
Do not commit secrets; use appropriate secret-management mechanisms.

#### QA-178-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these values called?

**PRACTICAL SCENARIO**
A test runner receives named configuration values through its process environment rather than hard-coded settings.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Environment Variables

**CORE CONCEPT**
Settings passed to a program through its environment.

**WHY THIS IS CORRECT**
They are supplied externally through the execution environment.

**TECHNICAL DEFINITION**
Named values supplied through a process environment to configure execution.

**KEY TAKEAWAY**
Do not commit secrets; use appropriate secret-management mechanisms.

---

### 179. Logs

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-179-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Logs  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Logs

**CORE CONCEPT**
Records of what happened inside a system.

**PRACTICAL EXAMPLE**
Inspect timestamped error records when a request fails.

**TECHNICAL DEFINITION**
Records generated by systems to document events and operational context.

**KEY TAKEAWAY**
Logs help explain behavior; avoid recording unnecessary sensitive data.

#### QA-179-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these records called?

**PRACTICAL SCENARIO**
QA examines records emitted by a service containing request IDs, event messages, and error details.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Logs

**CORE CONCEPT**
Records of what happened inside a system.

**WHY THIS IS CORRECT**
They document system events and operational context.

**TECHNICAL DEFINITION**
Records generated by systems to document events and operational context.

**KEY TAKEAWAY**
Logs help explain behavior; avoid recording unnecessary sensitive data.

---

### 180. Monitoring

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-180-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Monitoring  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Monitoring

**CORE CONCEPT**
Watching system signals to understand how it is working.

**PRACTICAL EXAMPLE**
Observe request latency, error rates, and service availability over time.

**TECHNICAL DEFINITION**
Systematic observation of system signals to assess health and performance.

**KEY TAKEAWAY**
Monitoring gathers signals; alerting notifies people when conditions require action.

#### QA-180-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What practice is this?

**PRACTICAL SCENARIO**
An operations team continuously watches health and performance signals to understand whether services are behaving normally.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Monitoring

**CORE CONCEPT**
Watching system signals to understand how it is working.

**WHY THIS IS CORRECT**
The system's signals are observed systematically.

**TECHNICAL DEFINITION**
Systematic observation of system signals to assess health and performance.

**KEY TAKEAWAY**
Monitoring gathers signals; alerting notifies people when conditions require action.

---

### 181. Alerting

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-181-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Alerting  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Alerting

**CORE CONCEPT**
Sending a notification when a system meets a warning condition.

**PRACTICAL EXAMPLE**
Notify the on-call engineer when the error rate crosses a defined threshold.

**TECHNICAL DEFINITION**
A mechanism that sends notifications when defined conditions require attention.

**KEY TAKEAWAY**
Useful alerts are actionable and avoid unnecessary noise.

#### QA-181-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
A system sends a notification when response latency exceeds an agreed warning condition.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Alerting

**CORE CONCEPT**
Sending a notification when a system meets a warning condition.

**WHY THIS IS CORRECT**
The notification is triggered by a defined condition requiring attention.

**TECHNICAL DEFINITION**
A mechanism that sends notifications when defined conditions require attention.

**KEY TAKEAWAY**
Useful alerts are actionable and avoid unnecessary noise.

---

### 182. Database

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-182-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Database  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Database

**CORE CONCEPT**
An organized place to store and access data.

**PRACTICAL EXAMPLE**
Store customers, orders, and payment records for retrieval.

**TECHNICAL DEFINITION**
An organized collection of stored data managed for retrieval and modification.

**KEY TAKEAWAY**
Databases are not necessarily relational.

#### QA-182-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What type of storage system is involved?

**PRACTICAL SCENARIO**
An application persists organized records so they can be queried, updated, and retrieved later.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Database

**CORE CONCEPT**
An organized place to store and access data.

**WHY THIS IS CORRECT**
It provides structured storage and access to data.

**TECHNICAL DEFINITION**
An organized collection of stored data managed for retrieval and modification.

**KEY TAKEAWAY**
Databases are not necessarily relational.

---

### 183. SQL

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-183-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** SQL  
**Question:** What is SQL?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** SQL

**CORE CONCEPT**
Structured Query Language (SQL) is used to query, define, and modify data in relational and compatible databases.

**PRACTICAL EXAMPLE**
Use `SELECT id FROM orders WHERE status = 'paid';`.

**TECHNICAL DEFINITION**
A language used to query, define, and manipulate data in relational and compatible database systems.

**KEY TAKEAWAY**
SQL is a language; a query is a specific request expressed in it or another language.

#### QA-183-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What language is it?

**PRACTICAL SCENARIO**
QA uses a standardized language with SELECT, INSERT, UPDATE, and DELETE to inspect relational data.

**Instruction:** Identify the correct term.

**BACK**

**Term:** SQL

**CORE CONCEPT**
Structured Query Language (SQL) is used to query, define, and modify data in relational and compatible databases.

**WHY THIS IS CORRECT**
These statements belong to SQL.

**TECHNICAL DEFINITION**
A language used to query, define, and manipulate data in relational and compatible database systems.

**KEY TAKEAWAY**
SQL is a language; a query is a specific request expressed in it or another language.

---

### 184. Query

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-184-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Query  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Query

**CORE CONCEPT**
A request for specific information from a data system.

**PRACTICAL EXAMPLE**
Request all orders placed within a particular date range.

**TECHNICAL DEFINITION**
A request to a data system, typically to retrieve specified information.

**KEY TAKEAWAY**
A query can use SQL or another data-access mechanism.

#### QA-184-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is the request called?

**PRACTICAL SCENARIO**
A tester sends a database request to retrieve records matching a condition.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Query

**CORE CONCEPT**
A request for specific information from a data system.

**WHY THIS IS CORRECT**
It asks a data system for specific information.

**TECHNICAL DEFINITION**
A request to a data system, typically to retrieve specified information.

**KEY TAKEAWAY**
A query can use SQL or another data-access mechanism.

---

### 185. Schema

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-185-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Schema  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Schema

**CORE CONCEPT**
The structure that defines how data is organized.

**PRACTICAL EXAMPLE**
Define an orders table with required columns, types, and constraints.

**TECHNICAL DEFINITION**
A definition of data structures and constraints, or a database namespace depending on context.

**KEY TAKEAWAY**
Schema can also refer to a database namespace in some systems.

#### QA-185-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this structural definition called?

**PRACTICAL SCENARIO**
A tester examines the documented structure of tables, keys, and permitted data types.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Schema

**CORE CONCEPT**
The structure that defines how data is organized.

**WHY THIS IS CORRECT**
It specifies how the data is organized and constrained.

**TECHNICAL DEFINITION**
A definition of data structures and constraints, or a database namespace depending on context.

**KEY TAKEAWAY**
Schema can also refer to a database namespace in some systems.

---

### 186. Migration

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-186-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Migration  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Migration

**CORE CONCEPT**
A controlled change to database structure or data.

**PRACTICAL EXAMPLE**
Add a new column and backfill existing records using a controlled script.

**TECHNICAL DEFINITION**
A controlled transition of database structure or data between defined states.

**KEY TAKEAWAY**
Test existing data, compatibility, and recovery when validating migrations.

#### QA-186-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What process is this?

**PRACTICAL SCENARIO**
A release changes the database from one defined structure to another while preserving required data.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Migration

**CORE CONCEPT**
A controlled change to database structure or data.

**WHY THIS IS CORRECT**
The database is moved between defined states in a controlled way.

**TECHNICAL DEFINITION**
A controlled transition of database structure or data between defined states.

**KEY TAKEAWAY**
Test existing data, compatibility, and recovery when validating migrations.

---

### 187. Cache

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-187-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Cache  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Cache

**CORE CONCEPT**
Temporary storage used to make repeated access faster.

**PRACTICAL EXAMPLE**
Store frequently retrieved product details temporarily to avoid repeated database reads.

**TECHNICAL DEFINITION**
A storage mechanism retaining reusable data to reduce access time or repeated work.

**KEY TAKEAWAY**
Check invalidation and stale-data behavior, not only speed.

#### QA-187-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
A service keeps reusable results in faster storage and serves later requests from it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Cache

**CORE CONCEPT**
Temporary storage used to make repeated access faster.

**WHY THIS IS CORRECT**
Stored results reduce repeated work and access time.

**TECHNICAL DEFINITION**
A storage mechanism retaining reusable data to reduce access time or repeated work.

**KEY TAKEAWAY**
Check invalidation and stale-data behavior, not only speed.

---

### 188. Docker

**Origin:** Original list · **Priority:** P3 · **Module:** Version Control and Operations

#### QA-188-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Docker  
**Question:** What is Docker?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Docker

**CORE CONCEPT**
A toolset for packaging and running applications in containers.

**PRACTICAL EXAMPLE**
Build an image using a Dockerfile and start it with `docker run`.

**TECHNICAL DEFINITION**
A platform and toolset for building images and running containerized applications.

**KEY TAKEAWAY**
Docker is a platform; a container is a runtime instance.

#### QA-188-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which platform is it?

**PRACTICAL SCENARIO**
A team uses a platform with Dockerfiles, images, and a command-line tool to run isolated application instances.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Docker

**CORE CONCEPT**
A toolset for packaging and running applications in containers.

**WHY THIS IS CORRECT**
Those tools and conventions identify Docker.

**TECHNICAL DEFINITION**
A platform and toolset for building images and running containerized applications.

**KEY TAKEAWAY**
Docker is a platform; a container is a runtime instance.

---

### 189. Container

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-189-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Container  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Container

**CORE CONCEPT**
An isolated runtime instance of an application and its dependencies, generally sharing the host kernel.

**PRACTICAL EXAMPLE**
Run an API and its dependencies in an isolated runtime instance.

**TECHNICAL DEFINITION**
An isolated runtime instance created from an image, running an application with its dependencies and generally sharing the host kernel.

**KEY TAKEAWAY**
An image is a template; a container is a running or created instance of it.

#### QA-189-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this running instance?

**PRACTICAL SCENARIO**
An application starts from an image in an isolated environment that generally shares the host kernel.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Container

**CORE CONCEPT**
An isolated runtime instance of an application and its dependencies, generally sharing the host kernel.

**WHY THIS IS CORRECT**
It is a containerized runtime rather than a complete separate virtual machine.

**TECHNICAL DEFINITION**
An isolated runtime instance created from an image, running an application with its dependencies and generally sharing the host kernel.

**KEY TAKEAWAY**
An image is a template; a container is a running or created instance of it.

---

### 190. Microservices

**Origin:** Original list · **Priority:** P3 · **Module:** Version Control and Operations

#### QA-190-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Microservices  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Microservices

**CORE CONCEPT**
Small independent services that work together as a system.

**PRACTICAL EXAMPLE**
Separate catalog, payment, and order management into independently deployable services.

**TECHNICAL DEFINITION**
An architectural style of independently deployable services with bounded responsibilities.

**KEY TAKEAWAY**
Service boundaries create integration, contract, and distributed failure risks.

#### QA-190-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What architectural style is this?

**PRACTICAL SCENARIO**
A system is built from services with bounded responsibilities that communicate through APIs or messaging and can be deployed independently.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Microservices

**CORE CONCEPT**
Small independent services that work together as a system.

**WHY THIS IS CORRECT**
Independent deployment and bounded responsibilities characterize the style.

**TECHNICAL DEFINITION**
An architectural style of independently deployable services with bounded responsibilities.

**KEY TAKEAWAY**
Service boundaries create integration, contract, and distributed failure risks.

---

### 191. Message Queue

**Origin:** Original list · **Priority:** P3 · **Module:** Version Control and Operations

#### QA-191-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Message Queue  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Message Queue

**CORE CONCEPT**
A place where messages wait until another service processes them.

**PRACTICAL EXAMPLE**
Publish an order event for an inventory worker to process later.

**TECHNICAL DEFINITION**
A messaging mechanism buffering messages between producers and consumers, often asynchronously.

**KEY TAKEAWAY**
Test delayed delivery, duplicates, ordering assumptions, and failed processing.

#### QA-191-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
A producer sends messages to a buffer, allowing a consumer to process them asynchronously.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Message Queue

**CORE CONCEPT**
A place where messages wait until another service processes them.

**WHY THIS IS CORRECT**
The buffer decouples sending from processing.

**TECHNICAL DEFINITION**
A messaging mechanism buffering messages between producers and consumers, often asynchronously.

**KEY TAKEAWAY**
Test delayed delivery, duplicates, ordering assumptions, and failed processing.

---

### 192. Incident

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-192-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Incident  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Incident

**CORE CONCEPT**
An event that affects normal service operation and needs attention.

**PRACTICAL EXAMPLE**
Investigate a live checkout slowdown that affects customer transactions.

**TECHNICAL DEFINITION**
An event disrupting, degrading, or threatening normal service operation and requiring response.

**KEY TAKEAWAY**
An incident can involve degradation without a complete outage.

#### QA-192-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What type of operational event is this?

**PRACTICAL SCENARIO**
A service is degraded, and an operations team coordinates investigation and restoration.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Incident

**CORE CONCEPT**
An event that affects normal service operation and needs attention.

**WHY THIS IS CORRECT**
Normal service is disrupted and requires a response.

**TECHNICAL DEFINITION**
An event disrupting, degrading, or threatening normal service operation and requiring response.

**KEY TAKEAWAY**
An incident can involve degradation without a complete outage.

---

### 193. Outage

**Origin:** Original list · **Priority:** P2 · **Module:** Version Control and Operations

#### QA-193-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** Outage  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Outage

**CORE CONCEPT**
A period when a service is unavailable.

**PRACTICAL EXAMPLE**
A payment service is unavailable to customers for 15 minutes.

**TECHNICAL DEFINITION**
A period of unavailability of a service or capability for affected users.

**KEY TAKEAWAY**
An outage is a form of service disruption; incidents can be broader.

#### QA-193-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that period called?

**PRACTICAL SCENARIO**
A live service cannot be accessed by affected users for a sustained period.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Outage

**CORE CONCEPT**
A period when a service is unavailable.

**WHY THIS IS CORRECT**
The service is unavailable rather than merely slower than usual.

**TECHNICAL DEFINITION**
A period of unavailability of a service or capability for affected users.

**KEY TAKEAWAY**
An outage is a form of service disruption; incidents can be broader.

---

### 194. SLA

**Origin:** Original list · **Priority:** P3 · **Module:** Version Control and Operations

#### QA-194-A · Conceptual understanding

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Software testing  
**Category:** ENGINEERING / OPERATIONS  
**Term:** SLA  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** SLA

**CORE CONCEPT**
A service-level agreement (SLA) defines commitments between a service provider and its customer, including how service levels are measured.

**PRACTICAL EXAMPLE**
Agree with a customer on availability commitments and how they are measured.

**TECHNICAL DEFINITION**
An agreement defining service commitments and related measurement or consequence terms.

**KEY TAKEAWAY**
An SLA is an agreement, not just an internal performance target.

#### QA-194-B · Practical application

**FRONT**

**Header:** Version Control and Operations  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this agreement?

**PRACTICAL SCENARIO**
A provider and customer have a formal agreement specifying service levels, measurement, and applicable consequences.

**Instruction:** Identify the correct term.

**BACK**

**Term:** SLA

**CORE CONCEPT**
A service-level agreement (SLA) defines commitments between a service provider and its customer, including how service levels are measured.

**WHY THIS IS CORRECT**
It defines contractual or agreed service commitments.

**TECHNICAL DEFINITION**
An agreement defining service commitments and related measurement or consequence terms.

**KEY TAKEAWAY**
An SLA is an agreement, not just an internal performance target.

---

## Testing Activities

### 195. Test Objective

**Origin:** Original list · **Priority:** P1 · **Module:** Testing Activities

#### QA-195-A · Conceptual understanding

**FRONT**

**Header:** Testing Activities  
**Subcategory:** Software testing  
**Category:** TEST ACTIVITY / CONCEPT  
**Term:** Test Objective  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Objective

**CORE CONCEPT**
The reason why a test or testing activity is performed.

**PRACTICAL EXAMPLE**
Set a goal to determine whether refund processing meets its requirements.

**TECHNICAL DEFINITION**
A purpose or goal that testing is intended to achieve.

**KEY TAKEAWAY**
A clear objective guides selection of tests and interpretation of results.

#### QA-195-B · Practical application

**FRONT**

**Header:** Testing Activities  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that stated purpose called?

**PRACTICAL SCENARIO**
Before writing cases, QA states that the purpose of testing is to reduce uncertainty about payment accuracy.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Objective

**CORE CONCEPT**
The reason why a test or testing activity is performed.

**WHY THIS IS CORRECT**
It describes what testing is intended to achieve.

**TECHNICAL DEFINITION**
A purpose or goal that testing is intended to achieve.

**KEY TAKEAWAY**
A clear objective guides selection of tests and interpretation of results.

---

### 196. Execute

**Origin:** Original list · **Priority:** P1 · **Module:** Testing Activities

#### QA-196-A · Conceptual understanding

**FRONT**

**Header:** Testing Activities  
**Subcategory:** Software testing  
**Category:** TEST ACTIVITY / CONCEPT  
**Term:** Execute  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Execute

**CORE CONCEPT**
To run a test or carry out an instruction.

**PRACTICAL EXAMPLE**
Run the selected authentication checks against the new build.

**TECHNICAL DEFINITION**
To carry out an instruction, program, or test procedure.

**KEY TAKEAWAY**
Executing a case is not the same as passing it; evaluate the result.

#### QA-196-B · Practical application

**FRONT**

**Header:** Testing Activities  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which verb describes that action?

**PRACTICAL SCENARIO**
A QA lead asks a tester to carry out a prepared test procedure rather than design or review it.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Execute

**CORE CONCEPT**
To run a test or carry out an instruction.

**WHY THIS IS CORRECT**
The action means carrying out the specified instructions.

**TECHNICAL DEFINITION**
To carry out an instruction, program, or test procedure.

**KEY TAKEAWAY**
Executing a case is not the same as passing it; evaluate the result.

---

## Extension A — QA Fundamentals and Principles

### 197. Static Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-197-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Static Testing  
**Question:** What is Static Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Static Testing

**CORE CONCEPT**
Checking work without running the software.

**PRACTICAL EXAMPLE**
Review a requirements document for contradictions without launching the application.

**TECHNICAL DEFINITION**
Evaluation of work products without executing the software under test.

**KEY TAKEAWAY**
Reviews and static analysis are forms of static testing.

#### QA-197-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which broad testing approach is this?

**PRACTICAL SCENARIO**
QA examines source code and requirements for defects without executing the software under test.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Static Testing

**CORE CONCEPT**
Checking work without running the software.

**WHY THIS IS CORRECT**
The evaluation does not require execution of the software.

**TECHNICAL DEFINITION**
Evaluation of work products without executing the software under test.

**KEY TAKEAWAY**
Reviews and static analysis are forms of static testing.

---

### 198. Dynamic Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-198-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Dynamic Testing  
**Question:** What is Dynamic Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Dynamic Testing

**CORE CONCEPT**
Checking software by running it.

**PRACTICAL EXAMPLE**
Run the checkout application and observe what happens after payment.

**TECHNICAL DEFINITION**
Testing that involves executing the software under test.

**KEY TAKEAWAY**
Dynamic testing can reveal failures; static testing can find defects without execution.

#### QA-198-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which broad approach is this?

**PRACTICAL SCENARIO**
A tester executes the software, supplies inputs, and evaluates its observed behavior.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Dynamic Testing

**CORE CONCEPT**
Checking software by running it.

**WHY THIS IS CORRECT**
The software under test is actually executed.

**TECHNICAL DEFINITION**
Testing that involves executing the software under test.

**KEY TAKEAWAY**
Dynamic testing can reveal failures; static testing can find defects without execution.

---

### 199. Debugging

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-199-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Debugging  
**Question:** What is Debugging?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Debugging

**CORE CONCEPT**
Finding and fixing the cause of a software problem.

**PRACTICAL EXAMPLE**
Investigate a failing calculation, locate the incorrect formula, and correct it.

**TECHNICAL DEFINITION**
The activity of locating, analyzing, and correcting causes of software defects.

**KEY TAKEAWAY**
Testing provides evidence of problems; debugging investigates and fixes causes.

#### QA-199-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What activity is this?

**PRACTICAL SCENARIO**
After QA reproduces a failure, a developer traces its cause, modifies the code, and checks the correction.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Debugging

**CORE CONCEPT**
Finding and fixing the cause of a software problem.

**WHY THIS IS CORRECT**
The developer locates and corrects the cause rather than just reporting the symptom.

**TECHNICAL DEFINITION**
The activity of locating, analyzing, and correcting causes of software defects.

**KEY TAKEAWAY**
Testing provides evidence of problems; debugging investigates and fixes causes.

---

### 200. Test Object

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-200-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Object  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Object

**CORE CONCEPT**
The thing being tested.

**PRACTICAL EXAMPLE**
Choose an API endpoint as the item to evaluate.

**TECHNICAL DEFINITION**
The work product, component, or system being evaluated by testing.

**KEY TAKEAWAY**
A test object may be code, a requirement, a component, or an entire system.

#### QA-200-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What formal term describes that item?

**PRACTICAL SCENARIO**
A test plan identifies the checkout service itself as the component being evaluated.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Object

**CORE CONCEPT**
The thing being tested.

**WHY THIS IS CORRECT**
It is the work product or system under evaluation.

**TECHNICAL DEFINITION**
The work product, component, or system being evaluated by testing.

**KEY TAKEAWAY**
A test object may be code, a requirement, a component, or an entire system.

---

### 201. Test Basis

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-201-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Test Basis  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Basis

**CORE CONCEPT**
Information that helps testers decide what to test.

**PRACTICAL EXAMPLE**
Use the approved refund policy and API specification to derive tests.

**TECHNICAL DEFINITION**
Information used as a basis for test analysis and design.

**KEY TAKEAWAY**
A weak or ambiguous test basis can lead to incorrect expectations.

#### QA-201-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What collective role do those sources play?

**PRACTICAL SCENARIO**
QA studies requirements, designs, and risk information before deciding what to test.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Basis

**CORE CONCEPT**
Information that helps testers decide what to test.

**WHY THIS IS CORRECT**
They provide the information used for test analysis and design.

**TECHNICAL DEFINITION**
Information used as a basis for test analysis and design.

**KEY TAKEAWAY**
A weak or ambiguous test basis can lead to incorrect expectations.

---

### 202. Testware

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-202-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Software testing  
**Category:** TEST CONCEPT  
**Term:** Testware  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Testware

**CORE CONCEPT**
The documents, data, scripts, and other items used for testing.

**PRACTICAL EXAMPLE**
Maintain test cases, scripts, test data, and reports as reusable assets.

**TECHNICAL DEFINITION**
Work products produced or used to support testing activities.

**KEY TAKEAWAY**
Testware includes more than executable automation code.

#### QA-202-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that term?

**PRACTICAL SCENARIO**
A team uses an umbrella term for the work products produced or used to support testing.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Testware

**CORE CONCEPT**
The documents, data, scripts, and other items used for testing.

**WHY THIS IS CORRECT**
All the listed assets support testing activities.

**TECHNICAL DEFINITION**
Work products produced or used to support testing activities.

**KEY TAKEAWAY**
Testware includes more than executable automation code.

---

### 203. Testing Shows The Presence Of Defects

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-203-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Testing Shows The Presence Of Defects  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Testing Shows The Presence Of Defects

**CORE CONCEPT**
Testing can reveal defects, but even successful tests cannot prove that no defects remain.

**PRACTICAL EXAMPLE**
A passed regression suite leaves open the possibility of undiscovered defects.

**TECHNICAL DEFINITION**
The principle that testing can reveal defects but cannot prove their absence.

**KEY TAKEAWAY**
Testing reduces uncertainty; it cannot prove that software is defect-free.

#### QA-203-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing principle explains this?

**PRACTICAL SCENARIO**
All planned checks pass, but the lead refuses to claim that the software contains no defects.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Testing Shows The Presence Of Defects

**CORE CONCEPT**
Testing can reveal defects, but even successful tests cannot prove that no defects remain.

**WHY THIS IS CORRECT**
Successful tests cannot establish the absence of every possible defect.

**TECHNICAL DEFINITION**
The principle that testing can reveal defects but cannot prove their absence.

**KEY TAKEAWAY**
Testing reduces uncertainty; it cannot prove that software is defect-free.

---

### 204. Exhaustive Testing Is Impossible

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-204-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Exhaustive Testing Is Impossible  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Exhaustive Testing Is Impossible

**CORE CONCEPT**
Testing every possible input and condition is impractical except for trivial systems.

**PRACTICAL EXAMPLE**
Select representative combinations instead of trying every possible password string.

**TECHNICAL DEFINITION**
The principle that testing every possible combination is impractical except in trivial cases.

**KEY TAKEAWAY**
Use systematic techniques and risk to select valuable tests.

#### QA-204-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing principle justifies this?

**PRACTICAL SCENARIO**
A feature has millions of possible input combinations, so QA prioritizes representative and risky cases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Exhaustive Testing Is Impossible

**CORE CONCEPT**
Testing every possible input and condition is impractical except for trivial systems.

**WHY THIS IS CORRECT**
Testing every combination is impractical for nontrivial systems.

**TECHNICAL DEFINITION**
The principle that testing every possible combination is impractical except in trivial cases.

**KEY TAKEAWAY**
Use systematic techniques and risk to select valuable tests.

---

### 205. Early Testing Saves Time And Money

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-205-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Early Testing Saves Time And Money  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Early Testing Saves Time And Money

**CORE CONCEPT**
Finding problems early can save time and money.

**PRACTICAL EXAMPLE**
Detect an ambiguous refund rule in a requirements review before implementation.

**TECHNICAL DEFINITION**
The principle that early testing can reduce later rework and cost.

**KEY TAKEAWAY**
Start quality activities early to shorten feedback and reduce rework.

#### QA-205-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which principle does this illustrate?

**PRACTICAL SCENARIO**
A team fixes a specification defect before it becomes code, avoiding later redesign and rework.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Early Testing Saves Time And Money

**CORE CONCEPT**
Finding problems early can save time and money.

**WHY THIS IS CORRECT**
Earlier detection prevents the defect from propagating through subsequent work.

**TECHNICAL DEFINITION**
The principle that early testing can reduce later rework and cost.

**KEY TAKEAWAY**
Start quality activities early to shorten feedback and reduce rework.

---

### 206. Tests Wear Out

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-206-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Tests Wear Out  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Tests Wear Out

**CORE CONCEPT**
Unchanged tests tend to find fewer new defects over time; tests need to evolve as the product and risks change.

**PRACTICAL EXAMPLE**
Refresh a regression suite with cases for new risks and recent defects.

**TECHNICAL DEFINITION**
The principle that unchanged repeated tests tend to find fewer new defects over time.

**KEY TAKEAWAY**
Keep valuable regression checks, but update and extend them as risks change.

#### QA-206-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing principle applies?

**PRACTICAL SCENARIO**
A team notices that its unchanged repeated checks rarely discover new defects, so it revises the suite.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Tests Wear Out

**CORE CONCEPT**
Unchanged tests tend to find fewer new defects over time; tests need to evolve as the product and risks change.

**WHY THIS IS CORRECT**
Repeated unchanged tests may become less effective at finding new problems.

**TECHNICAL DEFINITION**
The principle that unchanged repeated tests tend to find fewer new defects over time.

**KEY TAKEAWAY**
Keep valuable regression checks, but update and extend them as risks change.

---

### 207. Testing Is Context Dependent

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-207-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Testing Is Context Dependent  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Testing Is Context Dependent

**CORE CONCEPT**
Different products and situations need different testing approaches.

**PRACTICAL EXAMPLE**
Use different test approaches for a medical device and a casual game.

**TECHNICAL DEFINITION**
The principle that appropriate testing depends on the product and its context.

**KEY TAKEAWAY**
There is no universally optimal testing process for every context.

#### QA-207-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which principle applies?

**PRACTICAL SCENARIO**
QA chooses different levels of rigor, techniques, and evidence for products with different risks and constraints.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Testing Is Context Dependent

**CORE CONCEPT**
Different products and situations need different testing approaches.

**WHY THIS IS CORRECT**
The appropriate approach depends on the product and situation.

**TECHNICAL DEFINITION**
The principle that appropriate testing depends on the product and its context.

**KEY TAKEAWAY**
There is no universally optimal testing process for every context.

---

### 208. Absence-of-defects Fallacy

**Origin:** Recommended extension · **Priority:** P1 · **Module:** QA Fundamentals

#### QA-208-A · Conceptual understanding

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Fundamental principles  
**Category:** TESTING PRINCIPLE  
**Term:** Absence-of-defects Fallacy  
**Question:** What does this testing principle mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Absence-of-defects Fallacy

**CORE CONCEPT**
A product with few known defects can still fail if it does not meet actual user needs.

**PRACTICAL EXAMPLE**
A bug-free scheduling feature is still unusable for its intended workflow.

**TECHNICAL DEFINITION**
The principle that even software with few known defects may fail to meet user needs.

**KEY TAKEAWAY**
Validation matters even when verification and defect metrics look good.

#### QA-208-B · Practical application

**FRONT**

**Header:** QA Fundamentals  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing principle explains why that matters?

**PRACTICAL SCENARIO**
A product satisfies its written checks but does not solve the customer's actual problem.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Absence-of-defects Fallacy

**CORE CONCEPT**
A product with few known defects can still fail if it does not meet actual user needs.

**WHY THIS IS CORRECT**
Few known defects do not guarantee that the product meets user needs.

**TECHNICAL DEFINITION**
The principle that even software with few known defects may fail to meet user needs.

**KEY TAKEAWAY**
Validation matters even when verification and defect metrics look good.

---

## Extension B — Test Management and Reviews

### 209. Test Planning

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-209-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Planning  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Planning

**CORE CONCEPT**
Deciding what testing will achieve and how to organize it.

**PRACTICAL EXAMPLE**
Define objectives, scope, resources, and scheduling for upcoming testing.

**TECHNICAL DEFINITION**
Defining testing objectives and selecting an approach to achieve them within constraints.

**KEY TAKEAWAY**
Planning is an ongoing activity; a test plan records its decisions.

#### QA-209-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
A QA lead decides what testing must achieve and selects a feasible approach within staffing and time constraints.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Planning

**CORE CONCEPT**
Deciding what testing will achieve and how to organize it.

**WHY THIS IS CORRECT**
The team is organizing how to meet testing objectives.

**TECHNICAL DEFINITION**
Defining testing objectives and selecting an approach to achieve them within constraints.

**KEY TAKEAWAY**
Planning is an ongoing activity; a test plan records its decisions.

---

### 210. Test Analysis

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-210-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Analysis  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Analysis

**CORE CONCEPT**
Studying information to decide what needs to be tested.

**PRACTICAL EXAMPLE**
Analyze a checkout requirement to identify payment and error-handling conditions.

**TECHNICAL DEFINITION**
Analyzing the test basis to identify and prioritize test conditions.

**KEY TAKEAWAY**
Test analysis produces test conditions; test design produces test cases.

#### QA-210-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
QA examines specifications and risks, then identifies and prioritizes testable aspects before deriving cases.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Analysis

**CORE CONCEPT**
Studying information to decide what needs to be tested.

**WHY THIS IS CORRECT**
The team is determining what needs to be tested.

**TECHNICAL DEFINITION**
Analyzing the test basis to identify and prioritize test conditions.

**KEY TAKEAWAY**
Test analysis produces test conditions; test design produces test cases.

---

### 211. Test Implementation

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-211-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Implementation  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Implementation

**CORE CONCEPT**
Getting tests, data, and the environment ready to run.

**PRACTICAL EXAMPLE**
Create test data, organize suites, and configure the environment before execution.

**TECHNICAL DEFINITION**
Preparing and organizing testware, test data, procedures, and environments for execution.

**KEY TAKEAWAY**
Implementation prepares tests; execution runs and evaluates them.

#### QA-211-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
After cases are designed, QA prepares scripts, execution schedules, data, and the environment.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Implementation

**CORE CONCEPT**
Getting tests, data, and the environment ready to run.

**WHY THIS IS CORRECT**
The testware and resources are being made ready to run.

**TECHNICAL DEFINITION**
Preparing and organizing testware, test data, procedures, and environments for execution.

**KEY TAKEAWAY**
Implementation prepares tests; execution runs and evaluates them.

---

### 212. Test Execution

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-212-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Execution  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Execution

**CORE CONCEPT**
Running tests and checking and recording their results.

**PRACTICAL EXAMPLE**
Run a password-reset case, compare its result with the expectation, and record it.

**TECHNICAL DEFINITION**
Running tests, comparing observed and expected results, and recording findings.

**KEY TAKEAWAY**
Record enough context and evidence to interpret the results later.

#### QA-212-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
QA performs prepared tests, records actual outcomes, and reports differences from expected behavior.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Execution

**CORE CONCEPT**
Running tests and checking and recording their results.

**WHY THIS IS CORRECT**
The cases are being performed and evaluated.

**TECHNICAL DEFINITION**
Running tests, comparing observed and expected results, and recording findings.

**KEY TAKEAWAY**
Record enough context and evidence to interpret the results later.

---

### 213. Test Monitoring

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-213-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Monitoring  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Monitoring

**CORE CONCEPT**
Checking whether testing is progressing as planned.

**PRACTICAL EXAMPLE**
Track completed cases, outstanding risks, and defect trends against the plan.

**TECHNICAL DEFINITION**
Tracking testing progress and results against the plan.

**KEY TAKEAWAY**
Monitoring measures progress; control makes corrective decisions.

#### QA-213-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
A QA lead compares daily testing progress with planned milestones without yet changing the work.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Monitoring

**CORE CONCEPT**
Checking whether testing is progressing as planned.

**WHY THIS IS CORRECT**
The team is observing and evaluating progress against the plan.

**TECHNICAL DEFINITION**
Tracking testing progress and results against the plan.

**KEY TAKEAWAY**
Monitoring measures progress; control makes corrective decisions.

---

### 214. Test Control

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-214-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Control  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Control

**CORE CONCEPT**
Adjusting testing when progress does not match the plan.

**PRACTICAL EXAMPLE**
Reallocate testers to checkout after a critical defect delays the schedule.

**TECHNICAL DEFINITION**
Taking corrective actions to steer testing toward its objectives.

**KEY TAKEAWAY**
Control uses monitoring evidence to adapt testing.

#### QA-214-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
A lead changes the testing priorities and resources after monitoring reveals a deviation from the plan.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Control

**CORE CONCEPT**
Adjusting testing when progress does not match the plan.

**WHY THIS IS CORRECT**
Corrective action is taken to steer work toward its objectives.

**TECHNICAL DEFINITION**
Taking corrective actions to steer testing toward its objectives.

**KEY TAKEAWAY**
Control uses monitoring evidence to adapt testing.

---

### 215. Test Completion

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-215-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Testing activities  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Completion  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Completion

**CORE CONCEPT**
Wrapping up testing and recording results and lessons.

**PRACTICAL EXAMPLE**
Summarize results, archive reusable testware, and record lessons at release closure.

**TECHNICAL DEFINITION**
Consolidating test outcomes, preserving testware, and capturing lessons at a testing milestone.

**KEY TAKEAWAY**
Completion reports should communicate residual risks, not just pass counts.

#### QA-215-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which activity is this?

**PRACTICAL SCENARIO**
After a testing milestone, QA consolidates findings, communicates remaining risks, and preserves useful assets.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Completion

**CORE CONCEPT**
Wrapping up testing and recording results and lessons.

**WHY THIS IS CORRECT**
The team is wrapping up and capturing outcomes and learning.

**TECHNICAL DEFINITION**
Consolidating test outcomes, preserving testware, and capturing lessons at a testing milestone.

**KEY TAKEAWAY**
Completion reports should communicate residual risks, not just pass counts.

---

### 216. Entry Criteria

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-216-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Entry Criteria  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Entry Criteria

**CORE CONCEPT**
Conditions that should be met before testing starts.

**PRACTICAL EXAMPLE**
Require a deployable build, usable test data, and a functioning environment before system testing.

**TECHNICAL DEFINITION**
Conditions expected to be satisfied before starting a testing activity.

**KEY TAKEAWAY**
Entry criteria concern readiness to begin; exit criteria concern completion.

#### QA-216-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are those prerequisites called?

**PRACTICAL SCENARIO**
QA will not begin a planned test activity until its agreed prerequisites are satisfied.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Entry Criteria

**CORE CONCEPT**
Conditions that should be met before testing starts.

**WHY THIS IS CORRECT**
They define the conditions expected before testing starts.

**TECHNICAL DEFINITION**
Conditions expected to be satisfied before starting a testing activity.

**KEY TAKEAWAY**
Entry criteria concern readiness to begin; exit criteria concern completion.

---

### 217. Exit Criteria

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-217-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Exit Criteria  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Exit Criteria

**CORE CONCEPT**
Conditions that help decide when testing can finish.

**PRACTICAL EXAMPLE**
Agree on risk coverage and acceptable unresolved defects before closing a test phase.

**TECHNICAL DEFINITION**
Agreed conditions used to determine whether a testing activity can be considered complete.

**KEY TAKEAWAY**
Meeting exit criteria does not imply the complete absence of defects.

#### QA-217-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these conditions called?

**PRACTICAL SCENARIO**
A team evaluates whether agreed coverage and defect-related conditions are met before declaring testing complete.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Exit Criteria

**CORE CONCEPT**
Conditions that help decide when testing can finish.

**WHY THIS IS CORRECT**
They establish how to decide whether testing can finish.

**TECHNICAL DEFINITION**
Agreed conditions used to determine whether a testing activity can be considered complete.

**KEY TAKEAWAY**
Meeting exit criteria does not imply the complete absence of defects.

---

### 218. Review

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-218-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Review  
**Question:** What is Review?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Review

**CORE CONCEPT**
Examining a work product to find issues and improve it.

**PRACTICAL EXAMPLE**
Have peers examine a test plan for gaps and ambiguity.

**TECHNICAL DEFINITION**
A static evaluation of a work product, typically involving people.

**KEY TAKEAWAY**
Reviews can be applied to requirements, code, designs, and testware.

#### QA-218-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What static evaluation technique is this?

**PRACTICAL SCENARIO**
Several people read a work product and discuss issues without executing the software.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Review

**CORE CONCEPT**
Examining a work product to find issues and improve it.

**WHY THIS IS CORRECT**
People inspect a work product to identify improvements and defects.

**TECHNICAL DEFINITION**
A static evaluation of a work product, typically involving people.

**KEY TAKEAWAY**
Reviews can be applied to requirements, code, designs, and testware.

---

### 219. Static Analysis

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-219-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Static Analysis  
**Question:** What is Static Analysis?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Static Analysis

**CORE CONCEPT**
Using a tool to check code or other work without running it.

**PRACTICAL EXAMPLE**
Run a linter to detect unreachable code or suspicious constructs.

**TECHNICAL DEFINITION**
Tool-supported examination of a work product without executing it.

**KEY TAKEAWAY**
Static analysis can identify potential issues before runtime tests.

#### QA-219-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A tool inspects source code for rule violations without executing the program under test.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Static Analysis

**CORE CONCEPT**
Using a tool to check code or other work without running it.

**WHY THIS IS CORRECT**
The tool evaluates work products statically.

**TECHNICAL DEFINITION**
Tool-supported examination of a work product without executing it.

**KEY TAKEAWAY**
Static analysis can identify potential issues before runtime tests.

---

### 220. Confirmation Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-220-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Confirmation Testing  
**Question:** What is Confirmation Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Confirmation Testing

**CORE CONCEPT**
Running tests to confirm that a previously identified defect has been fixed.

**PRACTICAL EXAMPLE**
Verify that a previously reported duplicate-order defect no longer occurs after correction.

**TECHNICAL DEFINITION**
Testing performed to establish whether a previously identified defect has been corrected.

**KEY TAKEAWAY**
Confirmation testing is also commonly called retesting; it is not regression testing.

#### QA-220-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What formal term describes this purpose, commonly called retesting?

**PRACTICAL SCENARIO**
An ISTQB-oriented report records rerunning a specific failing case after its defect was repaired.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Confirmation Testing

**CORE CONCEPT**
Running tests to confirm that a previously identified defect has been fixed.

**WHY THIS IS CORRECT**
The objective is confirming that the identified defect was corrected.

**TECHNICAL DEFINITION**
Testing performed to establish whether a previously identified defect has been corrected.

**KEY TAKEAWAY**
Confirmation testing is also commonly called retesting; it is not regression testing.

---

### 221. Component Integration Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-221-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Component Integration Testing  
**Question:** What is Component Integration Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Component Integration Testing

**CORE CONCEPT**
Checking how components inside one system work together.

**PRACTICAL EXAMPLE**
Test communication between cart and pricing modules within one application.

**TECHNICAL DEFINITION**
Testing interfaces and interactions between components within a system.

**KEY TAKEAWAY**
Component integration focuses on internal component interfaces.

#### QA-221-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which integration level is this?

**PRACTICAL SCENARIO**
Two components of the same system exchange data, and QA checks their interface before whole-system testing.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Component Integration Testing

**CORE CONCEPT**
Checking how components inside one system work together.

**WHY THIS IS CORRECT**
The interacting components belong to the same system.

**TECHNICAL DEFINITION**
Testing interfaces and interactions between components within a system.

**KEY TAKEAWAY**
Component integration focuses on internal component interfaces.

---

### 222. System Integration Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-222-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** System Integration Testing  
**Question:** What is System Integration Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** System Integration Testing

**CORE CONCEPT**
Checking how separate systems communicate and work together.

**PRACTICAL EXAMPLE**
Check order-service communication with an external shipping platform.

**TECHNICAL DEFINITION**
Testing interfaces and interactions between a system and other systems or external services.

**KEY TAKEAWAY**
System integration targets interactions with other systems or external services.

#### QA-222-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which integration level is this?

**PRACTICAL SCENARIO**
QA validates the interface between a completed application and a separately operated external system.

**Instruction:** Identify the correct term.

**BACK**

**Term:** System Integration Testing

**CORE CONCEPT**
Checking how separate systems communicate and work together.

**WHY THIS IS CORRECT**
The interaction crosses system boundaries.

**TECHNICAL DEFINITION**
Testing interfaces and interactions between a system and other systems or external services.

**KEY TAKEAWAY**
System integration targets interactions with other systems or external services.

---

### 223. Maintenance Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-223-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Maintenance Testing  
**Question:** What is Maintenance Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Maintenance Testing

**CORE CONCEPT**
Testing an existing system after or around maintenance changes.

**PRACTICAL EXAMPLE**
Test an existing payroll system after a database upgrade and patch.

**TECHNICAL DEFINITION**
Testing an existing operational system in response to changes, migration, or retirement.

**KEY TAKEAWAY**
Use impact analysis to select appropriate confirmation and regression tests.

#### QA-223-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What broad testing context is this?

**PRACTICAL SCENARIO**
An operational application is modified, migrated, or retired, and QA evaluates related risks and behavior.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Maintenance Testing

**CORE CONCEPT**
Testing an existing system after or around maintenance changes.

**WHY THIS IS CORRECT**
Testing is driven by maintenance changes to an existing system.

**TECHNICAL DEFINITION**
Testing an existing operational system in response to changes, migration, or retirement.

**KEY TAKEAWAY**
Use impact analysis to select appropriate confirmation and regression tests.

---

### 224. Product Risk

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-224-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Product Risk  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Product Risk

**CORE CONCEPT**
The risk that a product may fail or cause harm.

**PRACTICAL EXAMPLE**
Identify incorrect payment totals as a potential source of customer harm.

**TECHNICAL DEFINITION**
A risk related to potential product quality problems and their consequences.

**KEY TAKEAWAY**
Product risks guide what and how deeply to test.

#### QA-224-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which type of risk is this?

**PRACTICAL SCENARIO**
A risk register lists the possibility of incorrect authorization allowing access to confidential data.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Product Risk

**CORE CONCEPT**
The risk that a product may fail or cause harm.

**WHY THIS IS CORRECT**
The threat concerns the quality of the product and its consequences.

**TECHNICAL DEFINITION**
A risk related to potential product quality problems and their consequences.

**KEY TAKEAWAY**
Product risks guide what and how deeply to test.

---

### 225. Project Risk

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-225-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Project Risk  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Project Risk

**CORE CONCEPT**
A risk that may stop a project from meeting its goals.

**PRACTICAL EXAMPLE**
Identify the risk that a required test environment will not be ready on time.

**TECHNICAL DEFINITION**
A risk threatening project objectives such as schedule, resources, or delivery.

**KEY TAKEAWAY**
Project risks influence planning, resources, and corrective actions.

#### QA-225-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which risk type is this?

**PRACTICAL SCENARIO**
A QA lead is concerned that staffing shortages and dependency delays will prevent the project from meeting its schedule.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Project Risk

**CORE CONCEPT**
A risk that may stop a project from meeting its goals.

**WHY THIS IS CORRECT**
The threat is to project objectives rather than directly to product behavior.

**TECHNICAL DEFINITION**
A risk threatening project objectives such as schedule, resources, or delivery.

**KEY TAKEAWAY**
Project risks influence planning, resources, and corrective actions.

---

### 226. Precondition

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-226-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Precondition  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Precondition

**CORE CONCEPT**
Something that must be true before a test starts.

**PRACTICAL EXAMPLE**
Ensure an active user account exists before starting a login test.

**TECHNICAL DEFINITION**
A condition or state that must hold before a test or action begins.

**KEY TAKEAWAY**
Clear preconditions improve reproducibility and prevent invalid test setups.

#### QA-226-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that starting condition called?

**PRACTICAL SCENARIO**
A case requires a paid, unshipped order to exist before its cancellation steps begin.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Precondition

**CORE CONCEPT**
Something that must be true before a test starts.

**WHY THIS IS CORRECT**
The state must be established before the test action begins.

**TECHNICAL DEFINITION**
A condition or state that must hold before a test or action begins.

**KEY TAKEAWAY**
Clear preconditions improve reproducibility and prevent invalid test setups.

---

### 227. Postcondition

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-227-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Postcondition  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Postcondition

**CORE CONCEPT**
Something expected to be true after a test finishes.

**PRACTICAL EXAMPLE**
After canceling an order, verify its final status is Canceled.

**TECHNICAL DEFINITION**
A condition expected to hold after a test or action has completed.

**KEY TAKEAWAY**
Postconditions may describe lasting state and cleanup expectations.

#### QA-227-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that required final state called?

**PRACTICAL SCENARIO**
A case specifies that no payment record should remain after a failed transaction has finished.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Postcondition

**CORE CONCEPT**
Something expected to be true after a test finishes.

**WHY THIS IS CORRECT**
It describes what should hold after the action completes.

**TECHNICAL DEFINITION**
A condition expected to hold after a test or action has completed.

**KEY TAKEAWAY**
Postconditions may describe lasting state and cleanup expectations.

---

### 228. Test Evidence

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-228-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Test Evidence  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Test Evidence

**CORE CONCEPT**
Information that supports what happened during a test.

**PRACTICAL EXAMPLE**
Attach a screenshot, relevant log extract, and request ID to a failed test record.

**TECHNICAL DEFINITION**
Recorded information supporting test outcomes, observations, or reported issues.

**KEY TAKEAWAY**
Evidence should be relevant, reproducible where possible, and free of unnecessary sensitive data.

#### QA-228-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this supporting material?

**PRACTICAL SCENARIO**
QA preserves observable records that support a reported difference between actual and expected results.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Test Evidence

**CORE CONCEPT**
Information that supports what happened during a test.

**WHY THIS IS CORRECT**
The records substantiate the test observation.

**TECHNICAL DEFINITION**
Recorded information supporting test outcomes, observations, or reported issues.

**KEY TAKEAWAY**
Evidence should be relevant, reproducible where possible, and free of unnecessary sensitive data.

---

### 229. Blocked Test

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-229-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** Blocked Test  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Blocked Test

**CORE CONCEPT**
A test that cannot be run or finished because something is blocking it.

**PRACTICAL EXAMPLE**
Mark a payment check as unable to run while its required sandbox is unavailable.

**TECHNICAL DEFINITION**
A test that cannot be executed or completed because a blocking condition prevents it.

**KEY TAKEAWAY**
Blocked is not the same as failed; document the blocking condition.

#### QA-229-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What status best describes the case?

**PRACTICAL SCENARIO**
A tester cannot complete a case because a required account has not been provisioned.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Blocked Test

**CORE CONCEPT**
A test that cannot be run or finished because something is blocking it.

**WHY THIS IS CORRECT**
An external prerequisite prevents execution or completion.

**TECHNICAL DEFINITION**
A test that cannot be executed or completed because a blocking condition prevents it.

**KEY TAKEAWAY**
Blocked is not the same as failed; document the blocking condition.

---

### 230. False Positive

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-230-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** False Positive  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** False Positive

**CORE CONCEPT**
A test result that indicates a target problem even though that problem is absent.

**PRACTICAL EXAMPLE**
An automated check reports a UI defect caused only by an outdated selector.

**TECHNICAL DEFINITION**
A result indicating a problem when the target problem is not present.

**KEY TAKEAWAY**
A false alarm can waste time and reduce trust in automation.

#### QA-230-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What type of detection error is this?

**PRACTICAL SCENARIO**
A check flags a payment calculation problem, but investigation confirms the calculation is correct.

**Instruction:** Identify the correct term.

**BACK**

**Term:** False Positive

**CORE CONCEPT**
A test result that indicates a target problem even though that problem is absent.

**WHY THIS IS CORRECT**
The test indicated a target problem that was absent.

**TECHNICAL DEFINITION**
A result indicating a problem when the target problem is not present.

**KEY TAKEAWAY**
A false alarm can waste time and reduce trust in automation.

---

### 231. False Negative

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Test Management and Reviews

#### QA-231-A · Conceptual understanding

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Software testing  
**Category:** TEST MANAGEMENT / REVIEW  
**Term:** False Negative  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** False Negative

**CORE CONCEPT**
A test result that does not indicate a target problem even though that problem is present.

**PRACTICAL EXAMPLE**
A weak assertion passes even though checkout stores the wrong total.

**TECHNICAL DEFINITION**
A result failing to indicate a problem that is actually present.

**KEY TAKEAWAY**
Passing checks can miss defects; assess whether assertions test meaningful outcomes.

#### QA-231-B · Practical application

**FRONT**

**Header:** Test Management and Reviews  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What detection error occurred?

**PRACTICAL SCENARIO**
An actual defect is present, but the automated check reports no problem because it never examines the affected field.

**Instruction:** Identify the correct term.

**BACK**

**Term:** False Negative

**CORE CONCEPT**
A test result that does not indicate a target problem even though that problem is present.

**WHY THIS IS CORRECT**
The test failed to detect a real problem.

**TECHNICAL DEFINITION**
A result failing to indicate a problem that is actually present.

**KEY TAKEAWAY**
Passing checks can miss defects; assess whether assertions test meaningful outcomes.

---

## Extension C — API and Automation Essentials

### 232. HTTP Method

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-232-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** HTTP Method  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** HTTP Method

**CORE CONCEPT**
A word telling the server what kind of operation the client requests.

**PRACTICAL EXAMPLE**
Use GET to retrieve an order and POST to request creation of a new one.

**TECHNICAL DEFINITION**
The part of an HTTP request specifying the semantics of the requested operation.

**KEY TAKEAWAY**
Choose methods according to their defined semantics and the API contract.

#### QA-232-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this part called?

**PRACTICAL SCENARIO**
A request includes a token such as GET, POST, PUT, PATCH, or DELETE that specifies operation semantics.

**Instruction:** Identify the correct term.

**BACK**

**Term:** HTTP Method

**CORE CONCEPT**
A word telling the server what kind of operation the client requests.

**WHY THIS IS CORRECT**
It identifies the intended HTTP operation semantics.

**TECHNICAL DEFINITION**
The part of an HTTP request specifying the semantics of the requested operation.

**KEY TAKEAWAY**
Choose methods according to their defined semantics and the API contract.

---

### 233. HTTP Header

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-233-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** HTTP Header  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** HTTP Header

**CORE CONCEPT**
Extra information sent with an HTTP request or response.

**PRACTICAL EXAMPLE**
Set `Content-Type: application/json` on a JSON request.

**TECHNICAL DEFINITION**
A metadata field in an HTTP message conveying control or representation information.

**KEY TAKEAWAY**
Headers are separate from the body and can influence behavior.

#### QA-233-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What are these fields?

**PRACTICAL SCENARIO**
An HTTP message includes named metadata fields such as Accept, Authorization, and Content-Type.

**Instruction:** Identify the correct term.

**BACK**

**Term:** HTTP Header

**CORE CONCEPT**
Extra information sent with an HTTP request or response.

**WHY THIS IS CORRECT**
They convey control or representation information about the message.

**TECHNICAL DEFINITION**
A metadata field in an HTTP message conveying control or representation information.

**KEY TAKEAWAY**
Headers are separate from the body and can influence behavior.

---

### 234. Query Parameter

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-234-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Query Parameter  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Query Parameter

**CORE CONCEPT**
A value added after the question mark in a URL.

**PRACTICAL EXAMPLE**
Use `/orders?status=paid` to filter a collection.

**TECHNICAL DEFINITION**
A parameter in the query component of a URI used to supply operation values.

**KEY TAKEAWAY**
Query parameters commonly filter, sort, or paginate results.

#### QA-234-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What type of values are these?

**PRACTICAL SCENARIO**
A client adds `page=2` and `sort=date` after the question mark in a URL.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Query Parameter

**CORE CONCEPT**
A value added after the question mark in a URL.

**WHY THIS IS CORRECT**
They belong to the URI's query component.

**TECHNICAL DEFINITION**
A parameter in the query component of a URI used to supply operation values.

**KEY TAKEAWAY**
Query parameters commonly filter, sort, or paginate results.

---

### 235. Path Parameter

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-235-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Path Parameter  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Path Parameter

**CORE CONCEPT**
A variable part inside the path of a URL.

**PRACTICAL EXAMPLE**
Use `/orders/42` where 42 fills a variable order ID in the route.

**TECHNICAL DEFINITION**
A variable value embedded in a URI path segment.

**KEY TAKEAWAY**
Path parameters often identify resources; query parameters provide additional operation inputs.

#### QA-235-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What kind of parameter is it?

**PRACTICAL SCENARIO**
An API route is documented as `/users/{id}`, and the client supplies a specific ID in that path segment.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Path Parameter

**CORE CONCEPT**
A variable part inside the path of a URL.

**WHY THIS IS CORRECT**
The value is embedded in the URL path.

**TECHNICAL DEFINITION**
A variable value embedded in a URI path segment.

**KEY TAKEAWAY**
Path parameters often identify resources; query parameters provide additional operation inputs.

---

### 236. API Contract

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-236-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** API Contract  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** API Contract

**CORE CONCEPT**
The agreement describing how an API should behave.

**PRACTICAL EXAMPLE**
Document valid order fields, error responses, and status codes for an endpoint.

**TECHNICAL DEFINITION**
An agreed specification of API operations, data formats, constraints, and behavior.

**KEY TAKEAWAY**
An API contract is a test basis, not a guarantee that implementation conforms.

#### QA-236-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this agreement?

**PRACTICAL SCENARIO**
A provider and consumer agree on operations, message structures, constraints, and expected behavior before implementation.

**Instruction:** Identify the correct term.

**BACK**

**Term:** API Contract

**CORE CONCEPT**
The agreement describing how an API should behave.

**WHY THIS IS CORRECT**
It defines the expected interface between the parties.

**TECHNICAL DEFINITION**
An agreed specification of API operations, data formats, constraints, and behavior.

**KEY TAKEAWAY**
An API contract is a test basis, not a guarantee that implementation conforms.

---

### 237. Contract Testing

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-237-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Contract Testing  
**Question:** What is Contract Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Contract Testing

**CORE CONCEPT**
Checking that services follow their agreed interface rules.

**PRACTICAL EXAMPLE**
Verify that an order service still returns the fields its consumers rely on.

**TECHNICAL DEFINITION**
Testing whether an interface provider or consumer conforms to agreed expectations.

**KEY TAKEAWAY**
Contract tests help detect incompatible interface changes early.

#### QA-237-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which technique is this?

**PRACTICAL SCENARIO**
A test checks whether provider responses and consumer expectations conform to their agreed interface, without running the full user journey.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Contract Testing

**CORE CONCEPT**
Checking that services follow their agreed interface rules.

**WHY THIS IS CORRECT**
The agreed interaction expectations are the basis for verification.

**TECHNICAL DEFINITION**
Testing whether an interface provider or consumer conforms to agreed expectations.

**KEY TAKEAWAY**
Contract tests help detect incompatible interface changes early.

---

### 238. Schema Validation

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-238-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Schema Validation  
**Question:** What is Schema Validation?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Schema Validation

**CORE CONCEPT**
Checking whether data matches its expected structure.

**PRACTICAL EXAMPLE**
Check that an API response contains a numeric ID and required string fields.

**TECHNICAL DEFINITION**
Checking data against a defined structure, types, and constraints.

**KEY TAKEAWAY**
Schema conformity does not guarantee correct business values.

#### QA-238-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What check is this?

**PRACTICAL SCENARIO**
QA validates a JSON document against a definition specifying required properties, data types, and allowed values.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Schema Validation

**CORE CONCEPT**
Checking whether data matches its expected structure.

**WHY THIS IS CORRECT**
The structure and constraints are evaluated against a schema.

**TECHNICAL DEFINITION**
Checking data against a defined structure, types, and constraints.

**KEY TAKEAWAY**
Schema conformity does not guarantee correct business values.

---

### 239. Idempotency

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-239-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Idempotency  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Idempotency

**CORE CONCEPT**
Repeating an identical operation has the same intended effect as performing it once.

**PRACTICAL EXAMPLE**
Send the same PUT update twice and verify that the intended resource state is unchanged after the first update.

**TECHNICAL DEFINITION**
The property that repeated identical operations have the same intended state effect as a single operation.

**KEY TAKEAWAY**
Idempotency concerns intended effects, not necessarily identical responses.

#### QA-239-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What property is this?

**PRACTICAL SCENARIO**
Repeating an identical operation has the same intended state effect as executing it once, even if response codes differ.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Idempotency

**CORE CONCEPT**
Repeating an identical operation has the same intended effect as performing it once.

**WHY THIS IS CORRECT**
The intended effect is unchanged by repetition.

**TECHNICAL DEFINITION**
The property that repeated identical operations have the same intended state effect as a single operation.

**KEY TAKEAWAY**
Idempotency concerns intended effects, not necessarily identical responses.

---

### 240. Pagination

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-240-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Pagination  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Pagination

**CORE CONCEPT**
Splitting a long list of results into smaller pages.

**PRACTICAL EXAMPLE**
Retrieve a product catalog 50 records at a time.

**TECHNICAL DEFINITION**
A mechanism dividing a collection of results into portions retrieved incrementally.

**KEY TAKEAWAY**
Test first and last pages, empty results, and duplicates or gaps.

#### QA-240-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
An API returns a limited batch of records and a cursor for obtaining the next batch.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Pagination

**CORE CONCEPT**
Splitting a long list of results into smaller pages.

**WHY THIS IS CORRECT**
The collection is divided into incrementally retrievable portions.

**TECHNICAL DEFINITION**
A mechanism dividing a collection of results into portions retrieved incrementally.

**KEY TAKEAWAY**
Test first and last pages, empty results, and duplicates or gaps.

---

### 241. CRUD

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-241-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** CRUD  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** CRUD

**CORE CONCEPT**
Create, read, update, and delete (CRUD) are four basic operations on stored data.

**PRACTICAL EXAMPLE**
Create a customer, retrieve it, update its address, and delete the record.

**TECHNICAL DEFINITION**
The four basic data operations: create, read, update, and delete.

**KEY TAKEAWAY**
CRUD describes data operations; HTTP methods do not always map one-to-one to them.

#### QA-241-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which acronym is it?

**PRACTICAL SCENARIO**
QA groups four basic stored-data operations into a common acronym.

**Instruction:** Identify the correct term.

**BACK**

**Term:** CRUD

**CORE CONCEPT**
Create, read, update, and delete (CRUD) are four basic operations on stored data.

**WHY THIS IS CORRECT**
The operations are create, read, update, and delete.

**TECHNICAL DEFINITION**
The four basic data operations: create, read, update, and delete.

**KEY TAKEAWAY**
CRUD describes data operations; HTTP methods do not always map one-to-one to them.

---

### 242. Cookie

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-242-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Cookie  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Cookie

**CORE CONCEPT**
A small value a website can store in a browser and receive later.

**PRACTICAL EXAMPLE**
Store a session identifier in a browser using a Set-Cookie response header.

**TECHNICAL DEFINITION**
A small piece of data stored by a browser and sent with eligible HTTP requests.

**KEY TAKEAWAY**
A cookie can carry a session identifier; it is not the session itself.

#### QA-242-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this value called?

**PRACTICAL SCENARIO**
A browser receives a small value and later includes it in eligible HTTP requests according to its attributes.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Cookie

**CORE CONCEPT**
A small value a website can store in a browser and receive later.

**WHY THIS IS CORRECT**
The browser stores and returns data according to cookie rules.

**TECHNICAL DEFINITION**
A small piece of data stored by a browser and sent with eligible HTTP requests.

**KEY TAKEAWAY**
A cookie can carry a session identifier; it is not the session itself.

---

### 243. Session

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-243-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Session  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Session

**CORE CONCEPT**
A way to keep related user interactions connected over time.

**PRACTICAL EXAMPLE**
Keep a shopper's cart associated with related requests during a visit.

**TECHNICAL DEFINITION**
A logical context linking related interactions of a user or client over time.

**KEY TAKEAWAY**
Test expiration, logout, and isolation between users.

#### QA-243-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this context called?

**PRACTICAL SCENARIO**
A web application maintains a logical context linking a user's interactions across separate requests.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Session

**CORE CONCEPT**
A way to keep related user interactions connected over time.

**WHY THIS IS CORRECT**
Related interactions are treated as part of the same ongoing context.

**TECHNICAL DEFINITION**
A logical context linking related interactions of a user or client over time.

**KEY TAKEAWAY**
Test expiration, logout, and isolation between users.

---

### 244. API Response Time

**Origin:** Recommended extension · **Priority:** P3 · **Module:** API and Automation Essentials

#### QA-244-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Web and interface fundamentals  
**Category:** API / AUTOMATION CONCEPT  
**Term:** API Response Time  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** API Response Time

**CORE CONCEPT**
How long an API takes to respond to a request.

**PRACTICAL EXAMPLE**
Measure how many milliseconds elapse from sending a request until receiving its response.

**TECHNICAL DEFINITION**
The elapsed time between an API request and response according to defined measurement points.

**KEY TAKEAWAY**
Define measurement boundaries and use percentiles when latency varies.

#### QA-244-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What metric is this?

**PRACTICAL SCENARIO**
QA records the elapsed interval between a client API request and a defined response completion point.

**Instruction:** Identify the correct term.

**BACK**

**Term:** API Response Time

**CORE CONCEPT**
How long an API takes to respond to a request.

**WHY THIS IS CORRECT**
The measurement concerns the time taken to respond.

**TECHNICAL DEFINITION**
The elapsed time between an API request and response according to defined measurement points.

**KEY TAKEAWAY**
Define measurement boundaries and use percentiles when latency varies.

---

### 245. Continuous Integration

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-245-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Delivery and automation  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Continuous Integration  
**Question:** What is Continuous Integration?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Continuous Integration

**CORE CONCEPT**
Frequently combining code changes and checking them automatically.

**PRACTICAL EXAMPLE**
Merge small changes frequently and run automated build and test checks.

**TECHNICAL DEFINITION**
Frequently integrating changes and validating integrations with automated checks.

**KEY TAKEAWAY**
CI reduces integration risk; it does not necessarily deploy to production.

#### QA-245-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What practice is this?

**PRACTICAL SCENARIO**
Developers integrate work often and receive immediate automated feedback on whether combined changes work.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Continuous Integration

**CORE CONCEPT**
Frequently combining code changes and checking them automatically.

**WHY THIS IS CORRECT**
Frequent integration and automated validation are its core elements.

**TECHNICAL DEFINITION**
Frequently integrating changes and validating integrations with automated checks.

**KEY TAKEAWAY**
CI reduces integration risk; it does not necessarily deploy to production.

---

### 246. Continuous Delivery

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-246-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Delivery and automation  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Continuous Delivery  
**Question:** What is Continuous Delivery?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Continuous Delivery

**CORE CONCEPT**
Keeping software ready to release whenever the team decides.

**PRACTICAL EXAMPLE**
Keep each validated build ready for production deployment with an approval step.

**TECHNICAL DEFINITION**
Keeping validated changes in a releasable state, with deployment potentially requiring approval.

**KEY TAKEAWAY**
Continuous delivery permits manual approval; continuous deployment automates it.

#### QA-246-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which practice is this?

**PRACTICAL SCENARIO**
A team automatically prepares releasable changes, but a person may still decide when to deploy them.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Continuous Delivery

**CORE CONCEPT**
Keeping software ready to release whenever the team decides.

**WHY THIS IS CORRECT**
The software is kept ready to release without requiring automatic production deployment.

**TECHNICAL DEFINITION**
Keeping validated changes in a releasable state, with deployment potentially requiring approval.

**KEY TAKEAWAY**
Continuous delivery permits manual approval; continuous deployment automates it.

---

### 247. Continuous Deployment

**Origin:** Recommended extension · **Priority:** P3 · **Module:** API and Automation Essentials

#### QA-247-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Delivery and automation  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Continuous Deployment  
**Question:** What is Continuous Deployment?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Continuous Deployment

**CORE CONCEPT**
Automatically putting validated changes into production.

**PRACTICAL EXAMPLE**
Automatically deploy each change that passes the required production pipeline gates.

**TECHNICAL DEFINITION**
Automatically deploying changes to production after required checks succeed.

**KEY TAKEAWAY**
Strong automated validation and operational safeguards are essential.

#### QA-247-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which practice is this?

**PRACTICAL SCENARIO**
A team's validated changes reach production automatically without a separate manual deployment decision.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Continuous Deployment

**CORE CONCEPT**
Automatically putting validated changes into production.

**WHY THIS IS CORRECT**
Successful checks lead directly to automated production deployment.

**TECHNICAL DEFINITION**
Automatically deploying changes to production after required checks succeed.

**KEY TAKEAWAY**
Strong automated validation and operational safeguards are essential.

---

### 248. Wait Condition

**Origin:** Recommended extension · **Priority:** P2 · **Module:** API and Automation Essentials

#### QA-248-A · Conceptual understanding

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Delivery and automation  
**Category:** API / AUTOMATION CONCEPT  
**Term:** Wait Condition  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Wait Condition

**CORE CONCEPT**
A condition a test waits for before taking the next action.

**PRACTICAL EXAMPLE**
Wait for a confirmation banner to become visible before asserting its content.

**TECHNICAL DEFINITION**
A condition that must be satisfied before automated test execution proceeds.

**KEY TAKEAWAY**
Condition-based waiting reduces timing-related instability compared with arbitrary sleeps.

#### QA-248-B · Practical application

**FRONT**

**Header:** API and Automation Essentials  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What mechanism is this?

**PRACTICAL SCENARIO**
An automated test proceeds only when a button becomes enabled rather than sleeping for a fixed number of seconds.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Wait Condition

**CORE CONCEPT**
A condition a test waits for before taking the next action.

**WHY THIS IS CORRECT**
A defined condition controls when the next action runs.

**TECHNICAL DEFINITION**
A condition that must be satisfied before automated test execution proceeds.

**KEY TAKEAWAY**
Condition-based waiting reduces timing-related instability compared with arbitrary sleeps.

---

## Extension D — Practical QA

### 249. Manual Testing

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Practical QA

#### QA-249-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Manual Testing  
**Question:** What is Manual Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Manual Testing

**CORE CONCEPT**
A person performs the test instead of having code run all its steps.

**PRACTICAL EXAMPLE**
A tester personally completes a refund flow and evaluates the result.

**TECHNICAL DEFINITION**
Testing in which a person primarily performs test actions or evaluations.

**KEY TAKEAWAY**
Manual testing can be structured and tool-assisted; it is not synonymous with ad hoc testing.

#### QA-249-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What execution approach is this?

**PRACTICAL SCENARIO**
QA follows a case using human judgment and interactions instead of having code perform every step.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Manual Testing

**CORE CONCEPT**
A person performs the test instead of having code run all its steps.

**WHY THIS IS CORRECT**
A person primarily performs the test actions and evaluation.

**TECHNICAL DEFINITION**
Testing in which a person primarily performs test actions or evaluations.

**KEY TAKEAWAY**
Manual testing can be structured and tool-assisted; it is not synonymous with ad hoc testing.

---

### 250. Defect Report Status

**Origin:** Recommended extension · **Priority:** P1 · **Module:** Practical QA

#### QA-250-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Defect Report Status  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Defect Report Status

**CORE CONCEPT**
A label showing where a reported problem is in the workflow.

**PRACTICAL EXAMPLE**
Mark a resolved issue as Fixed while it awaits verification.

**TECHNICAL DEFINITION**
A label representing a defect report's current position in its management workflow.

**KEY TAKEAWAY**
Status is one point in a defect lifecycle, not the entire workflow.

#### QA-250-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is that label called?

**PRACTICAL SCENARIO**
A defect ticket displays a label such as Open, In Progress, or Closed to show its current workflow position.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Defect Report Status

**CORE CONCEPT**
A label showing where a reported problem is in the workflow.

**WHY THIS IS CORRECT**
The label indicates the current state of the report.

**TECHNICAL DEFINITION**
A label representing a defect report's current position in its management workflow.

**KEY TAKEAWAY**
Status is one point in a defect lifecycle, not the entire workflow.

---

### 251. Known Issue

**Origin:** Recommended extension · **Priority:** P2 · **Module:** Practical QA

#### QA-251-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Known Issue  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Known Issue

**CORE CONCEPT**
A documented problem that the team already knows about.

**PRACTICAL EXAMPLE**
Document an unresolved export limitation in release notes.

**TECHNICAL DEFINITION**
An identified and documented issue that remains present or has a recognized limitation.

**KEY TAKEAWAY**
A known issue is not necessarily accepted permanently; communicate its impact.

#### QA-251-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this problem commonly called?

**PRACTICAL SCENARIO**
The team has already identified and recorded a problem that remains present in the released version.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Known Issue

**CORE CONCEPT**
A documented problem that the team already knows about.

**WHY THIS IS CORRECT**
The issue is recognized and documented even though it remains unresolved.

**TECHNICAL DEFINITION**
An identified and documented issue that remains present or has a recognized limitation.

**KEY TAKEAWAY**
A known issue is not necessarily accepted permanently; communicate its impact.

---

### 252. Workaround

**Origin:** Recommended extension · **Priority:** P2 · **Module:** Practical QA

#### QA-252-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Workaround  
**Question:** What does this term mean?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Workaround

**CORE CONCEPT**
A temporary way to avoid a problem without fixing it.

**PRACTICAL EXAMPLE**
Use the desktop version temporarily because mobile export is broken.

**TECHNICAL DEFINITION**
A temporary procedure reducing or avoiding a problem without correcting its cause.

**KEY TAKEAWAY**
A workaround mitigates impact; it does not resolve the underlying defect.

#### QA-252-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** What is this temporary solution?

**PRACTICAL SCENARIO**
Support advises users to complete a task through a different route until the underlying defect is fixed.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Workaround

**CORE CONCEPT**
A temporary way to avoid a problem without fixing it.

**WHY THIS IS CORRECT**
It avoids or reduces the problem without correcting its cause.

**TECHNICAL DEFINITION**
A temporary procedure reducing or avoiding a problem without correcting its cause.

**KEY TAKEAWAY**
A workaround mitigates impact; it does not resolve the underlying defect.

---

### 253. Reliability Testing

**Origin:** Recommended extension · **Priority:** P3 · **Module:** Practical QA

#### QA-253-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Reliability Testing  
**Question:** What is Reliability Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Reliability Testing

**CORE CONCEPT**
Checking whether software keeps working correctly over time.

**PRACTICAL EXAMPLE**
Measure whether a service performs required operations correctly over a defined period.

**TECHNICAL DEFINITION**
Testing whether required functions are performed under stated conditions for a specified period.

**KEY TAKEAWAY**
Reliability includes consistency over time, not just one successful execution.

#### QA-253-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which quality characteristic is being tested?

**PRACTICAL SCENARIO**
QA evaluates the ability of a system to continue operating correctly under stated conditions over time.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Reliability Testing

**CORE CONCEPT**
Checking whether software keeps working correctly over time.

**WHY THIS IS CORRECT**
The focus is sustained correct operation under specified conditions.

**TECHNICAL DEFINITION**
Testing whether required functions are performed under stated conditions for a specified period.

**KEY TAKEAWAY**
Reliability includes consistency over time, not just one successful execution.

---

### 254. Recovery Testing

**Origin:** Recommended extension · **Priority:** P3 · **Module:** Practical QA

#### QA-254-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Recovery Testing  
**Question:** What is Recovery Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Recovery Testing

**CORE CONCEPT**
Checking whether a system can recover after a failure.

**PRACTICAL EXAMPLE**
Interrupt a service in a controlled test environment and verify restoration of operation and required data.

**TECHNICAL DEFINITION**
Testing whether a system can restore operation and data after failures or interruptions.

**KEY TAKEAWAY**
Assess both restoration time and whether required data is recovered correctly.

#### QA-254-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing type is this?

**PRACTICAL SCENARIO**
QA simulates a service failure and measures whether normal operation and data can be restored.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Recovery Testing

**CORE CONCEPT**
Checking whether a system can recover after a failure.

**WHY THIS IS CORRECT**
The tests evaluate recovery following an interruption.

**TECHNICAL DEFINITION**
Testing whether a system can restore operation and data after failures or interruptions.

**KEY TAKEAWAY**
Assess both restoration time and whether required data is recovered correctly.

---

### 255. Internationalization Testing

**Origin:** Recommended extension · **Priority:** P3 · **Module:** Practical QA

#### QA-255-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Internationalization Testing  
**Question:** What is Internationalization Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Internationalization Testing

**CORE CONCEPT**
Checking whether software can support multiple languages and regional conventions without major structural changes.

**PRACTICAL EXAMPLE**
Check that a UI can accommodate longer translations and right-to-left text without redesign.

**TECHNICAL DEFINITION**
Testing whether a product can support multiple locales without substantial structural changes.

**KEY TAKEAWAY**
Internationalization enables locale support; localization adapts the product to a specific locale.

#### QA-255-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which testing type is this?

**PRACTICAL SCENARIO**
Before translating into specific languages, QA verifies Unicode handling, locale-sensitive formats, and flexible layouts.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Internationalization Testing

**CORE CONCEPT**
Checking whether software can support multiple languages and regional conventions without major structural changes.

**WHY THIS IS CORRECT**
The product's readiness to support multiple locales is being evaluated.

**TECHNICAL DEFINITION**
Testing whether a product can support multiple locales without substantial structural changes.

**KEY TAKEAWAY**
Internationalization enables locale support; localization adapts the product to a specific locale.

---

### 256. Soak Testing

**Origin:** Recommended extension · **Priority:** P3 · **Module:** Practical QA

#### QA-256-A · Conceptual understanding

**FRONT**

**Header:** Practical QA  
**Subcategory:** Software testing  
**Category:** TEST TYPE / PRACTICE  
**Term:** Soak Testing  
**Question:** What is Soak Testing?  
**Instruction:** Explain the concept in your own words.

**BACK**

**Term:** Soak Testing

**CORE CONCEPT**
Testing a system under continuous load for a long time.

**PRACTICAL EXAMPLE**
Run steady representative traffic for 24 hours and monitor memory growth.

**TECHNICAL DEFINITION**
Performance testing under sustained load over an extended period to detect degradation.

**KEY TAKEAWAY**
Soak testing targets degradation over time rather than peak overload.

#### QA-256-B · Practical application

**FRONT**

**Header:** Practical QA  
**Subcategory:** Practical application  
**Category:** IDENTIFY THE CONCEPT  
**Question:** Which performance subtype is this?

**PRACTICAL SCENARIO**
QA maintains a stable workload overnight to reveal gradual latency increases and resource leaks.

**Instruction:** Identify the correct term.

**BACK**

**Term:** Soak Testing

**CORE CONCEPT**
Testing a system under continuous load for a long time.

**WHY THIS IS CORRECT**
The distinguishing factor is prolonged sustained workload.

**TECHNICAL DEFINITION**
Performance testing under sustained load over an extended period to detect degradation.

**KEY TAKEAWAY**
Soak testing targets degradation over time rather than peak overload.

---

## Reference material

The following references were listed in the source Spanish deck and are retained for further study. This English adaptation has not independently checked each entry against all linked material. Consult the official references when preparing for certification or implementing tools.

- [ISTQB CTFL v4.0.1 syllabus](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) and [glossary](https://glossary.istqb.org/)
- [Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [MDN HTTP reference](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [Postman](https://learning.postman.com/docs/getting-started/overview/), [GraphQL](https://graphql.org/learn/), [OpenAPI](https://spec.openapis.org/oas/latest.html)
- [Git](https://git-scm.com/docs/git), [Docker](https://docs.docker.com/reference/glossary/)
- [Selenium](https://www.selenium.dev/documentation/), [Cypress](https://docs.cypress.io/), [Playwright](https://playwright.dev/docs/intro), [Appium](https://appium.io/docs/en/latest/)
- [JUnit](https://docs.junit.org/), [TestNG](https://testng.org/documentation.html), [pytest](https://docs.pytest.org/), [Cucumber](https://cucumber.io/docs/cucumber/api/)

## Content integrity

256 unique concept IDs; 256 A cards and 256 B cards. All required content fields are populated. The technical terminology is intended for learning, not as an official exam glossary.
