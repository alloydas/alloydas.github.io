---
layout: landing
title: About
permalink: /
subtitle: >
  PhD Student · <a href="https://www.iastate.edu/">Iowa State University</a> ·
  Advised by <a href="https://www.me.iastate.edu/faculty/soumik-sarkar/">Prof. Soumik Sarkar</a>

profile:
  align: right
  image: prof_pic.jpg
  image_circular: false
  more_info: >
    <p>Ames, Iowa, USA</p>
    <p><a href="mailto:alloyuit@gmail.com">alloyuit@gmail.com</a></p>

news: true
announcements:
  enabled: true
  scrollable: true # adds a scrollbar if there are more than 3 news items
  limit: 5 # leave blank to include all the news in the `_data/news.yml` file
selected_papers: true
social: true
chart:
  echarts: true
---

## Research at a Glance

<div class="row mt-3">
  <div class="col-sm-6" markdown="1">

**Publication Timeline**

```echarts
{
  "tooltip": { "trigger": "axis" },
  "grid": { "left": "5%", "right": "5%", "bottom": "10%", "containLabel": true },
  "xAxis": {
    "type": "category",
    "data": [{% for y in site.data.pub_stats.years %}"{{ y.year }}"{% unless forloop.last %}, {% endunless %}{% endfor %}],
    "axisLabel": { "color": "#666" }
  },
  "yAxis": {
    "type": "value",
    "name": "Papers",
    "minInterval": 1,
    "axisLabel": { "color": "#666" }
  },
  "series": [
    {
      "name": "Publications",
      "type": "bar",
      "barMaxWidth": 40,
      "data": [{% for y in site.data.pub_stats.years %}{{ y.count }}{% unless forloop.last %}, {% endunless %}{% endfor %}],
      "itemStyle": {
        "color": {
          "type": "linear",
          "x": 0, "y": 0, "x2": 0, "y2": 1,
          "colorStops": [
            { "offset": 0, "color": "#4f8ef7" },
            { "offset": 1, "color": "#7fcfe8" }
          ]
        },
        "borderRadius": [4, 4, 0, 0]
      },
      "label": { "show": true, "position": "top" }
    }
  ]
}
```

  </div>
  <div class="col-sm-6" markdown="1">

**Research Skills**

```echarts
{
  "tooltip": {},
  "radar": {
    "indicator": [
      { "name": "Computer Vision", "max": 10 },
      { "name": "Deep Learning", "max": 10 },
      { "name": "Multi-modal Learning", "max": 10 },
      { "name": "Scene Text Spotting", "max": 10 },
      { "name": "Agricultural AI", "max": 10 },
      { "name": "3D Reconstruction", "max": 10 }
    ],
    "radius": "65%"
  },
  "series": [
    {
      "type": "radar",
      "data": [
        {
          "value": [9, 9, 8, 9, 7, 6],
          "name": "Expertise",
          "areaStyle": { "opacity": 0.3 },
          "lineStyle": { "color": "#4f8ef7", "width": 2 },
          "itemStyle": { "color": "#4f8ef7" }
        }
      ]
    }
  ]
}
```

  </div>
</div>

<div class="row mt-2">
  <div class="col-sm-12" markdown="1">

**Publication Venues**

```echarts
{
  "tooltip": { "trigger": "item", "formatter": "{b}: {c} papers ({d}%)" },
  "legend": {
    "orient": "vertical",
    "right": "5%",
    "top": "center"
  },
  "series": [
    {
      "type": "pie",
      "radius": ["35%", "60%"],
      "center": ["38%", "50%"],
      "avoidLabelOverlap": true,
      "itemStyle": { "borderRadius": 6, "borderColor": "#fff", "borderWidth": 2 },
      "label": { "show": false },
      "emphasis": {
        "label": { "show": true, "fontSize": 13, "fontWeight": "bold" }
      },
      "data": [
        { "value": 5, "name": "WACV / ICRA / ICPR", "itemStyle": { "color": "#4f8ef7" } },
        { "value": 3, "name": "Journals (KBS / MTA / Eco. Inf.)", "itemStyle": { "color": "#7fcfe8" } },
        { "value": 4, "name": "ICDAR / ECML PKDD (LNCS)", "itemStyle": { "color": "#5cc88a" } },
        { "value": 3, "name": "Preprints / Workshops", "itemStyle": { "color": "#f7a64f" } },
        { "value": 4, "name": "IJPRAI / AIP / Springer series", "itemStyle": { "color": "#e87c7c" } }
      ]
    }
  ]
}
```

  </div>
</div>
