# Chart Relationship Catalog

Use the reader's recognition task to choose a chart. The same business topic can need different charts when the decision changes.

## Why the original catalog missed Sankey charts

The original M01 list named `flow` as one relationship and mapped it only to funnel charts or process diagrams. That rule was too coarse. It did not distinguish a single sequence from quantitative branching, merging, or movement between categories. The course therefore had no selection rule for a Sankey chart, and it also missed the closely related alluvial and chord forms.

## Relationship and chart families

| Reader needs to recognize | Useful chart families | Selection rule | Main boundary |
|---|---|---|---|
| Compare categories | Horizontal bar, dot plot | Use position or length to show rank and gaps. | A total ranking does not show return, causation, or incremental effect. |
| See change over time | Line, slope chart | Use a time axis when direction, pace, peaks, or turning points matter. | A trend does not explain why the change happened. |
| See parts of one whole | Stacked bar, 100% stacked bar, pie, donut | Use a shared denominator and mutually exclusive parts. | Overlapping metrics cannot be added into a composition. |
| See spread across observations | Histogram, box plot, strip plot | Show variation, clusters, skew, and outliers. | An average can hide the distribution. |
| See a numeric relationship | Scatter, bubble chart | Put two measured variables on comparable axes. | Correlation does not establish causation. |
| See one sequential path | Funnel, process diagram | Use a funnel for quantitative stage drop-off and a process diagram for a qualitative sequence. | A funnel does not show branching or movement between multiple destinations. |
| See quantitative branching or merging | Sankey | Use link width to encode a conserved quantity moving from sources through intermediate nodes to destinations. | Widths need a shared unit and a defined scope. The chart does not prove causation. |
| See category movement across stages or periods | Alluvial | Use bands to show how groups change category between ordered stages or time points. | It can suggest continuity when categories were redefined or records cannot be matched. |
| See many-to-many flows around a set of nodes | Chord diagram | Use a circular link when reciprocal or cross-group flows are the main question and the node count is small. | Crossing links become unreadable quickly, so it is poor for precise ranking. |

## Flow selection check

Before choosing a flow chart, ask:

1. Is there one path with drop-off? Choose a funnel.
2. Are quantities branching or merging between nodes? Choose a Sankey.
3. Are categories changing across ordered stages or periods? Choose an alluvial chart.
4. Are many-to-many links between a small set of nodes the main question? Consider a chord diagram.
5. Is the sequence only conceptual and not quantitative? Choose a process diagram.

For every flow chart, state the unit, time range, node definitions, and whether the links represent counts, money, people, energy, or another quantity.

## Learning coverage

M01 now teaches flow as a family with five subtypes. The offline demo includes a quantitative Sankey example so the learner can compare it with category comparison, composition, and trend views. The practice task asks the learner to justify a flow-chart choice using the decision question and data relationship.
