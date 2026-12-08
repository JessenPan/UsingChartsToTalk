# Session 01: Chart Selection

Date: 2026-11-23
Module: M01 Chart Selection
Status: In progress

## 0. Concept Frame and HTML Demo

Knowledge frame: A chart is an encoding tool that helps a reader recognize a relationship. First decide whether the reader needs a comparison, trend, composition, distribution, numeric relationship, or flow; then choose the chart form. Compare and Composition use attributed revenue by channel. Trend uses monthly revenue. Flow uses `channel_funnel.csv` when the reader must follow counted records between sources, stages, and outcomes.

Demo: Open [`demo.html`](./demo.html). Switch between Compare, Composition, and Trend before reading the notes. Write down what becomes easy to see in each view.

Observation notes:

- Compare: Quickly shows which channel has the highest revenue.
- Composition: Shows the parts of the whole and which channel contributes the most.
- Trend: Shows rises, dips, and turning points in monthly revenue.

## 1. Recall Check

Answer from memory. Do not look up the answers first.

### Q1 Definition

Is chart selection mainly choosing a visual form, or choosing the relationship the reader must recognize? Explain in your own words.

Answer: Choose the relationship the reader must recognize, because different relationships give readers different information.

### Q2 Judgment

To show a manager which channel contributed the most revenue, would you choose a pie chart, horizontal bar chart, or line chart? Why?

Answer: Use a horizontal bar chart. The longest bar shows which channel has the highest revenue.

### Q3 Transfer

If the manager must decide which channel should receive more budget next month, what additional data is needed to avoid making the decision from revenue total alone?

Answer: "I don't know."

Guided retry: "budget."

Recall feedback: Q1 and Q2 are correct. For composition, name the share of the total; for comparison, focus on rank or gaps. For Q3, check how much each channel actually spent during the same period. A budget is a plan; actual spend is what was spent. Past revenue and spend do not show what extra spending would bring.

## 2. Practice Task

Time: 30-45 minutes.

Audience and decision: A marketing manager must decide what to investigate before changing next month's channel budgets.

Data: `data/sales_monthly.csv` (January to December 2025) and `data/channel_funnel.csv` (five channels; reporting period not specified). Revenue and spend are in Chinese yuan (CNY). Funnel counts can support a Sankey practice only when the record definition and reporting period are stated.

Complete these steps:

1. Write three different management questions. Each question must use a different data relationship. Include one flow question that could use a funnel or Sankey chart.
2. Choose one chart for each question and give one reason.
3. Choose one question and make a chart or Markdown sketch.
4. Write a conclusion in no more than three sentences.
5. Explain why you did not use another common chart.

Constraints: The data is synthetic. Do not assume that the two files cover the same period. Channel revenue and actual spend do not show how much additional revenue or profit a larger budget would bring.

## 3. Practice Output

Audience:

Decision:

Claim:

Chart:

Data scope and grain:

Chart code or image path:

## 4. Feynman Explanation

Audience: A colleague who does not do data analysis but needs to review a business report.

Core:

Mechanism:

Example:

Boundary:

## 5. Review

Score: __/10

Most serious issue:

Smallest revision:

Change after revision:

## 6. Review Card

Recall question for next review:

Review date:

## 7. Next Step

Start with three management questions, each using a different data relationship. Share those before building the chart.

