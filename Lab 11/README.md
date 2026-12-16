# Lab 11 — Data Visualization

This lab contains Questions 25–28. It introduces visual ways to understand data using Matplotlib, Seaborn, Pandas and Plotly.

## Program index

| Question | File | Task |
|---|---|---|
| 25 | [25.py](25.py) | Plot monthly sales and identify high/low values |
| 26 | [26.py](26.py) | Show the relationship between study hours and marks |
| 27 | [27.py](27.py) | Visualize subject-score distributions using Seaborn |
| 28 | [28.py](28.py) | Create an interactive marks chart using Plotly |

## Install dependencies

```bash
python -m pip install matplotlib pandas seaborn plotly
```

Run:

```bash
python "Lab 11/25.py"
python "Lab 11/26.py"
python "Lab 11/27.py"
python "Lab 11/28.py"
```

A Matplotlib chart normally opens in a plotting window. Plotly may open a browser tab or render an interactive chart depending on the environment.

## Before the programs: what is data visualization?

Data visualization means representing data graphically so patterns, comparisons, distributions and unusual values are easier to understand.

A good chart should have:
- A suitable chart type for the question.
- A clear title.
- Labelled axes and units.
- A readable legend when multiple data series are present.
- A scale that does not mislead the viewer.

## Q25 — Monthly sales line chart

A line chart connects observations in an ordered sequence. It is useful when the horizontal axis represents time or another meaningful order.

Typical program flow:
1. Store month labels and sales values.
2. Pass them to Matplotlib's plotting function.
3. Add markers, labels, title and grid.
4. Identify the highest and lowest sales values using `max()`, `min()` or their indices.
5. Display the chart.

A line chart helps reveal trends, rises, falls and peaks. It is not usually the best choice for unrelated categories with no natural order.

## Q26 — Scatter plot

A scatter plot displays pairs of numerical observations as points. Here, one coordinate represents study hours and the other represents marks.

Use a scatter plot to investigate whether two variables appear associated. A positive pattern means larger values of one variable tend to occur with larger values of the other; a negative pattern means the reverse. A visible association alone does not prove causation.

## Q27 — Seaborn distribution visualization

Seaborn is a statistical visualization library built on Matplotlib and works naturally with Pandas DataFrames.

A box plot summarizes a numerical distribution:
- The line inside the box is the median.
- The box spans the first to third quartiles.
- The interquartile range (IQR) is (Q_3-Q_1).
- Whiskers show the range under the plotting rule.
- Points beyond whiskers may be displayed as potential outliers.

A heatmap represents a table of values using color intensity. It is useful for comparing many values at once, but a colour scale and labels are important for interpretation.

## Q28 — Interactive Plotly chart

Plotly Express offers a high-level interface for creating interactive charts. Depending on the chart, users can hover to inspect values, zoom, pan and hide series.

A typical workflow is to place the data in a DataFrame, call a Plotly Express chart function, add titles/labels and display the figure. Interactivity helps exploration, but a chart still needs meaningful labels and an appropriate scale.

## Choosing the right chart

| Need | Suitable chart |
|---|---|
| Trend over time | Line chart |
| Relationship between two numeric variables | Scatter plot |
| Compare distributions | Box plot |
| Compare values in a matrix | Heatmap |
| Explore data interactively | Plotly chart |

## Common mistakes

- Using a line chart when categories have no meaningful order.
- Forgetting axis labels, units or title.
- Assuming correlation proves causation.
- Comparing box plots without understanding median and quartiles.
- Using a heatmap without a readable scale or annotations.
- Choosing a misleading axis range or colour scale.
- Forgetting to call `plt.show()` in a normal desktop Matplotlib script.

## Viva preparation

1. What is data visualization?
2. When should a line chart be used?
3. What does a scatter plot show?
4. What is correlation? Does it prove causation?
5. What is the median?
6. Define first quartile and third quartile.
7. What is the interquartile range?
8. What is an outlier in a box plot?
9. What does a heatmap represent?
10. Differentiate Matplotlib and Seaborn.
11. What is a Pandas DataFrame?
12. What makes a Plotly chart interactive?
13. Why should every chart have axis labels?
14. How can a misleading scale affect interpretation?
