# Session 02: November Slow-Cache Increase Pie Chart

Date: 2026-12-03
Module: M01 Chart Selection
Status: Complete

Delivery mode: Sequential single task. Present one learner-facing prompt at a time and wait for the response before continuing.

## 0. Concept Frame and HTML Demo

A pie chart shows composition. Composition means how separate parts make up one total. The smallest example is 60, 30, and 10, which become 60%, 30%, and 10% of the whole. A common mistake is using a pie chart when values overlap or do not share one denominator. Use a pie chart only when the categories are mutually exclusive parts of the same total and the number of categories is small.

Demo: Open [`demo.html`](./demo.html). Observe the slice sizes, exact values, and percentages before reading the notes.

The demo uses a donut chart, a pie chart with a hole in the middle. The total sits in the center and each slice shows its percentage. For example, Item 1 takes up 51.65% of the ring.

The chart uses the four values supplied in the prompt:

- Item 1: 45,579,435, or 51.65%
- Item 2: 19,469,436, or 22.06%
- Item 3: 14,174,014, or 16.06%
- Item 4: 9,028,856, or 10.23%
- Total: 88,251,741

Category names were not supplied, so the demo uses neutral labels.

## 1. Recall Check

### Observation

Learner answer: "it tells the total increase and which part occupies how much"

Follow-up limitation: "It doesn't tell the growth of each part."

Feedback: Correctly identifies the total and each part's share, and gives a valid limitation about growth over time.

Answer in simple English.

### Q1 Definition

Learner answer: "it tells the percentage of each part in a thing"

Feedback: Correctly defines the part-to-whole relationship.

What relationship does a pie chart show?

### Q2 Judgment

Learner answer: "four values must be exclusive"

Correction: "four values must be exclusive and fill up the whole"

Feedback: Correct after correction. The values must be mutually exclusive and together fill the whole total.

What must be true about the four values before a pie chart is appropriate?

### Q3 Transfer

Learner answer: "I don't know"

Guided retry: Choose a bar chart or a table, then explain how it avoids implying that overlapping metrics add up to one whole.

Learner clarification request: "what does a bar chart look like"

Support provided: A bar chart uses separate bars to compare values. Longer bars mean larger values, and each bar has a category label. Linked to the horizontal bar example in `sessions/01-chart-selection/demo.html`.

Learner question: "is table a chart ?"

Support provided: A table is a structured data display with exact values in rows and columns. A bar chart uses bar length to make comparisons visible. Both can show overlapping metrics without implying that they form one total.

Learner answer: "A bar chart cause it's a chart and has better visibility"

Feedback: Bar chart is a reasonable choice. The reason needs to connect to overlapping metrics and explain that separate bars support comparison without implying one whole.

Refined answer requested: "separate bars let readers compare overlapping metrics without treating them as parts of one whole"

Feedback: Correct. Separate bars support comparison while preserving the fact that the metrics overlap.

If the four values are overlapping metrics, which chart or table would you use instead, and why?

## 2. Practice Task

Audience: A manager reviewing November slow-cache growth.

Decision: Decide which item contributes the largest share of the total and should be investigated first.

Data: Four November counts, with a total of 88,251,741. Units are counts. Category definitions were not provided.

Deliverable: Use the HTML demo, replace Item 1 to Item 4 with the real category names when they are available, and write a conclusion in no more than three sentences.

Current practice action: Write the conclusion first. State which item has the largest share, include the total, and say what the chart cannot explain.

Learner conclusion: "the largest share item is item1. the total is 88,251,741. The chart can't explain the growth of one specified item."

Feedback: Correctly identifies Item 1, the total, and the limitation. Minimal revision requested: add Item 1's exact share, 51.65%.

Revision: "Item 1's exact share occupies 51.65% of the total."

Feedback: Revision adds the exact share and completes the required evidence for the conclusion.

Limitation: Do not claim a cause from the shares alone. A larger share identifies priority for investigation, not the reason for the increase.

Acceptance standard: The chart shows exact values and percentages, states the total, and makes the part-to-whole question clear.

## 3. Feynman Explanation

Learner response:

```text
Object: pie chart
Core: it matters that all parts comprises the one total and they are exclusive. we can see the percentage of each part in the one total.
Mechanism: Each part has different size in the chart and we can visibly see that.
Example: the gender number in a class. 45 male, 55 female. the total is :100
Boundary: we can tell the growth of each part compared to last year.
```

Feedback: Object, core, mechanism, and example are understandable. The boundary is reversed. A pie chart cannot show growth over time from a single composition view.

Minimal revision requested: Rewrite only the Boundary line.

Revision: "if items are overlapping metrics, the percentages should not be added or interpreted as a composition"

Feedback: Correct. The boundary identifies the denominator problem and avoids treating overlapping metrics as parts of one whole.

Explain the chart using this format:

```text
Object: What am I explaining?
Core: Why does it matter?
Mechanism: How does the pie chart encode the information?
Example: Give one concrete example from this chart.
Boundary: When would this chart be misleading?
```

## 4. Review

Score: 8/10

Evidence: The learner identified the part-to-whole relationship, stated that categories must be mutually exclusive and fill one total, selected a bar chart for overlapping metrics, completed a conclusion with Item 1, 51.65%, the total of 88,251,741, and a limitation, then corrected the Feynman boundary.

Most serious issue: The original boundary statement reversed the limitation and needed correction.

Smallest revision: State that overlapping metrics should not be added or interpreted as one composition.

Change after revision: The boundary now correctly describes when a pie chart is misleading.

## 5. Review Card

Recall question for next review: When should a pie chart not be used?

Review date: 2026-12-04

## 6. Next Step

Start with one observation prompt. After the learner submits it, present the recall questions one at a time, followed by one practice action at a time.


## 7. End-of-Study Assessment

Level: L1 Guided Foundation

Assessment status: Provisional

Evidence: Session 02 scored 8/10. The learner identified part-to-whole composition, stated the mutual-exclusion and shared-total rule, selected a bar chart for overlapping metrics, wrote a bounded conclusion, and corrected the misleading boundary.

Strengths: Basic relationship recognition, willingness to revise, and clear identification of chart limits after prompting.

Knowledge gaps: Independent data framing, causal and time-trend boundaries, full M00/M01 completion, and action-oriented conclusions.

Next promotion gate: Complete M00 and M01 independently with data scope, conclusion, limitation, and one revision, then earn two 8/10 reviews including one from M02.

Study ended: 2026-12-03
