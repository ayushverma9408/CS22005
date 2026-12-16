# Lab 11 — Data Visualization

This lab contains Questions 25–28. It introduces visual ways to understand data using Matplotlib, Seaborn, Pandas and Plotly.

> **How to use this guide:** First look at the chart examples, then read what each chart communicates, and finally run the matching Python program. The reference pictures below are embedded from the official Matplotlib and Seaborn documentation. They illustrate chart types; they are not screenshots of the exact output from our sample data.

## Program index

| Question | File | Task | Output created after running |
|---|---|---|---|
| 25 | [25.py](25.py) | Monthly sales line and bar charts | Two PNG charts in outputs/ |
| 26 | [26.py](26.py) | Histograms and study-hours scatter plot | Three PNG charts in outputs/ |
| 27 | [27.py](27.py) | Box plot, pair plot and correlation heatmap | Three PNG charts in outputs/ |
| 28 | [28.py](28.py) | Interactive Plotly marks chart | Interactive HTML file in outputs/ |

## Install dependencies

~~~bash
python -m pip install matplotlib pandas seaborn plotly
~~~

Run from the repository root:

~~~bash
python "Lab 11/25.py"
python "Lab 11/26.py"
python "Lab 11/27.py"
python "Lab 11/28.py"
~~~

Matplotlib and Seaborn charts normally appear in plotting windows. Plotly opens an interactive chart using the available browser/notebook renderer. Each script also saves its chart output in an outputs folder beside the script.

---

## Visual guide: which chart should I use?

A chart is a way of answering a question about data. Different chart types answer different questions:

| Question you want to answer | Chart |
|---|---|
| How does a value change over time? | Line chart |
| Which category has the largest value? | Bar chart |
| How are numerical values distributed? | Histogram |
| Do two numerical variables move together? | Scatter plot |
| How spread out are groups of values? | Box plot |
| How are many numerical variables related? | Pair plot |
| Which variables have stronger positive or negative correlations? | Heatmap |

### A few chart types at a glance

**Line chart** — connects values in an ordered sequence. Useful for trends over time.

![Example line plot from Matplotlib documentation](https://matplotlib.org/stable/_images/sphx_glr_plot_thumb.png)

**Bar chart** — compares values between separate categories.

![Example bar chart from Matplotlib documentation](https://matplotlib.org/stable/_images/sphx_glr_bar_thumb.png)

**Histogram** — groups numerical observations into intervals called bins. The height of a bar shows how many observations fall in that interval.

![Example histogram from Matplotlib documentation](https://matplotlib.org/stable/_images/sphx_glr_hist_plot_thumb.png)

**Scatter plot** — each dot represents a pair of numerical values. A pattern may suggest an association, but it does not by itself prove that one variable causes the other.

![Example scatter plot from Matplotlib documentation](https://matplotlib.org/stable/_images/sphx_glr_scatter_plot_thumb.png)

**Box plot** — summarises a distribution using quartiles, median and whiskers. Potential outliers may appear as separate points.

![Example box plot from Matplotlib documentation](https://matplotlib.org/stable/_images/sphx_glr_boxplot_plot_thumb.png)

**Pair plot** — places pairwise plots for several numerical variables into a grid. The diagonal panels show each variable's distribution.

![Example pair plot from Seaborn documentation](https://seaborn.pydata.org/_images/scatterplot_matrix.png)

**Heatmap** — represents values in a table using colour intensity. In this lab, it visualises the correlation matrix.

![Example correlation heatmap from Seaborn documentation](https://seaborn.pydata.org/_images/many_pairwise_correlations.png)

Image sources: [Matplotlib plot types](https://matplotlib.org/stable/plot_types/) and [Seaborn example gallery](https://seaborn.pydata.org/examples/index.html). These are embedded reference images hosted by the original documentation websites; see the linked pages for the original examples and source code.

---

## Before the programs: what is data visualization?

**Data visualization** means representing data graphically so patterns, comparisons, distributions and unusual values are easier to understand.

A good chart should have:
- A suitable chart type for the question.
- A clear title.
- Labelled axes and units.
- A readable legend when multiple data series are present.
- A scale that does not mislead the viewer.

### Basic Matplotlib vocabulary

| Function / term | Meaning |
|---|---|
| plt.figure(figsize=(w, h)) | Creates a figure and sets its size |
| plt.plot(x, y) | Draws a line chart |
| plt.bar(x, y) | Draws a bar chart |
| plt.hist(values, bins=n) | Draws a histogram |
| plt.scatter(x, y) | Draws a scatter plot |
| plt.title() | Adds a chart title |
| plt.xlabel(), plt.ylabel() | Labels the axes |
| plt.grid() | Adds grid lines |
| plt.tight_layout() | Adjusts spacing to reduce clipping |
| plt.savefig(path) | Saves the figure to an image file |
| plt.show() | Displays the figure |

The code saves images before calling show(), so you can open the PNG output later even after closing the plot window.

---

## Q25 — Monthly sales line chart and bar chart

### Understand the data

The program stores twelve month names in months and twelve sales values in sales. The value at a particular index belongs to the month at the same index.

For example:
- months[0] is Jan.
- sales[0] is 45000.
- Therefore, January sales are Rs 45,000.

The program finds the largest and smallest values using max() and min(). The index() method then finds the position of that value so the matching month can be printed.

### Why create two charts?

- The **line chart** makes the rise and fall of sales across months easy to follow.
- The **bar chart** makes it easier to compare each month's sales as a separate category.

### Expected result from the supplied data

~~~text
Highest Sales: Dec 80000
Lowest Sales: Jan 45000
~~~

The program saves:
- outputs/25_monthly_sales_line.png
- outputs/25_monthly_sales_bar.png

### Important concept: corresponding indexes

The two lists must have the same length. Otherwise, a month may not have a matching sales value. The program checks this before plotting.

---

## Q26 — Histograms and scatter plot

This question uses two lists of numerical data:
- hours: study hours for each student.
- scores: examination score for the same student.

The two values at a matching index belong to the same student. For example, the first student's data is 8 study hours and 65 marks.

### Histogram

A histogram groups numerical values into ranges called **bins**. It answers: “How many observations fall in each interval?”

The program creates one histogram for study hours and another for examination scores.

The number of bins affects how detailed the distribution looks. Too few bins can hide patterns; too many can make the chart noisy.

### Scatter plot

The scatter plot uses:
- X-axis: study hours per week.
- Y-axis: examination scores.

Each dot represents one student. If dots generally rise from left to right, the variables show a positive association in this sample. This does **not** prove that extra study hours alone caused higher marks; other factors may also matter.

The program saves:
- outputs/26_study_hours_histogram.png
- outputs/26_scores_histogram.png
- outputs/26_hours_vs_scores_scatter.png

---

## Q27 — Seaborn: box plot, pair plot and heatmap

### What is Seaborn?

Seaborn is a statistical data-visualization library built on Matplotlib. It works well with Pandas DataFrames and provides high-level functions for common statistical charts.

The program creates a DataFrame containing marks in Mathematics, Physics, Chemistry and English.

### 1. Box plot

A box plot summarises a numerical distribution:
- The line inside the box is the **median** (second quartile, Q2).
- The lower edge of the box is the first quartile (Q1).
- The upper edge is the third quartile (Q3).
- The interquartile range is IQR = Q3 - Q1.
- Whiskers extend according to the plotting rule.
- Points beyond the whiskers may be shown as potential outliers.

A box plot helps compare the spread and central position of subject marks.

### 2. Pair plot

A pair plot displays pairwise relationships between numerical columns. For example, it helps inspect whether students with higher Mathematics marks also tend to have higher Physics marks.

The diagonal panels show each individual variable's distribution. The off-diagonal panels show relationships between pairs of variables.

### 3. Correlation heatmap

The program first calculates the correlation matrix using Pandas:

~~~python
corr = df.corr(numeric_only=True)
~~~

Correlation coefficients range from -1 to +1:

| Value | General interpretation |
|---:|---|
| Close to +1 | Strong positive linear relationship |
| Close to 0 | Weak or no linear relationship |
| Close to -1 | Strong negative linear relationship |

The heatmap uses colour to make the correlation matrix easier to scan. The annotation option prints the numerical value in each cell.

**Remember:** correlation does not establish causation. A high correlation between two subjects does not prove that one subject's marks cause the other subject's marks.

The program saves:
- outputs/27_subject_boxplot.png
- outputs/27_subject_pairplot.png
- outputs/27_subject_correlation_heatmap.png

---

## Q28 — Interactive bar chart using Plotly

### What is Plotly?

Plotly is a graphing library for interactive visualizations. Plotly Express (plotly.express, commonly imported as px) provides short, high-level functions for creating charts from data.

### Understand the program

1. Student names and marks are stored in lists.
2. A Pandas DataFrame combines the lists into columns.
3. px.bar() creates a bar chart using the Student and Mathematics columns.
4. color="Mathematics" colours bars according to their marks.
5. text="Mathematics" places the mark values on the bars.
6. update_traces() adjusts the label position.
7. update_layout() sets the vertical-axis range and chart theme.
8. write_html() saves the interactive chart as a standalone HTML file.
9. fig.show() displays the chart.

### What makes it interactive?

When you open the generated HTML chart in a browser, you can typically:
- Hover over a bar to inspect values.
- Zoom into a region.
- Pan around the chart.
- Reset the view.

The program saves:

outputs/28_interactive_marks_chart.html

Unlike a PNG image, the HTML output keeps the interactive chart behaviour. The file includes the Plotly JavaScript library so it can be opened locally without relying on a CDN.

Official reference: [Plotly Express in Python](https://plotly.com/python/plotly-express/) and [Plotly bar charts](https://plotly.com/python/bar-charts/).

---

## Matplotlib vs Seaborn vs Plotly

| Library | Main strength | Used in |
|---|---|---|
| Matplotlib | Flexible control over individual chart elements | Q25 and Q26 |
| Seaborn | Statistical plots with concise commands | Q27 |
| Plotly | Interactive charts | Q28 |

Seaborn is built on Matplotlib. Plotly has its own figure and rendering system.

## Common mistakes

- Using a line chart for unrelated categories that have no natural order.
- Confusing a histogram (numerical intervals) with a bar chart (categories).
- Forgetting that matching list indexes must refer to the same observation.
- Assuming correlation proves causation.
- Reading the box as the full minimum-to-maximum range; the box represents Q1 to Q3.
- Treating every point beyond a box-plot whisker as an error; it may be a valid unusual observation.
- Forgetting axis labels, units or chart title.
- Saving a figure after closing it.
- Assuming Plotly's interactive HTML output is the same as a static PNG.

## Viva preparation — Questions with answers

**1. What is data visualization?**  
It is the graphical representation of data to make patterns, trends and comparisons easier to understand.

**2. What is Matplotlib?**  
Matplotlib is a Python library for creating static, animated and interactive visualizations.

**3. When should a line chart be used?**  
When the data has a meaningful order, especially when showing changes over time.

**4. What is the difference between a line chart and a bar chart?**  
A line chart highlights trends across an ordered axis; a bar chart compares values across separate categories.

**5. What is a histogram?**  
A histogram groups numerical observations into bins and shows the frequency in each bin.

**6. What is a bin?**  
A bin is an interval or range used to group numerical observations in a histogram.

**7. What is a scatter plot?**  
It displays pairs of numerical values as points to help inspect their relationship.

**8. What is correlation?**  
Correlation measures the direction and strength of association between variables.

**9. Does correlation prove causation?**  
No. Correlation alone cannot establish that one variable causes another.

**10. What is the median?**  
The median is the middle value after sorting the observations.

**11. What are Q1 and Q3?**  
Q1 is the first quartile (25th percentile); Q3 is the third quartile (75th percentile).

**12. What is the interquartile range?**  
IQR is Q3 minus Q1. It measures the spread of the middle 50% of observations.

**13. What does a box plot show?**  
It summarises a distribution using quartiles, median and whiskers, and may show potential outliers.

**14. What is a pair plot?**  
It displays pairwise relationships between numerical variables, with individual distributions on the diagonal.

**15. What is a heatmap?**  
It represents a matrix of values using colour intensity.

**16. What is a correlation matrix?**  
It is a table containing pairwise correlation coefficients between numerical variables.

**17. Differentiate Matplotlib and Seaborn.**  
Matplotlib provides flexible plotting primitives; Seaborn builds on Matplotlib and offers a higher-level interface for statistical graphics.

**18. What is a Pandas DataFrame?**  
A two-dimensional labelled data structure organised into rows and columns.

**19. What is Plotly Express?**  
It is Plotly's high-level Python interface for creating figures with concise function calls.

**20. What makes a Plotly chart interactive?**  
The browser-rendered chart supports interactions such as hover inspection, zooming and panning.

**21. What does savefig() do?**  
It saves a Matplotlib figure to a file, such as PNG or PDF.

**22. What does fig.write_html() do in Plotly?**  
It writes a Plotly figure to an HTML file that can be opened in a web browser.

**23. Why should charts have labelled axes?**  
Axis labels tell the viewer what each dimension represents and, where relevant, its units.

**24. Why can a misleading scale be a problem?**  
It can exaggerate or hide differences and cause the viewer to draw an incorrect conclusion.

---

## Final checklist

- [ ] Install Matplotlib, Pandas, Seaborn and Plotly.
- [ ] Run Q25 and inspect the line and bar PNG files.
- [ ] Run Q26 and inspect both histograms and the scatter plot.
- [ ] Run Q27 and compare the box plot, pair plot and heatmap.
- [ ] Run Q28 and open the saved HTML chart in a browser.
- [ ] Practise explaining which question each chart answers.
- [ ] Prepare the meaning of median, quartiles, IQR and correlation for viva.
