---
layout: about_modern
title: About
permalink: /
subtitle: >
  PhD Student · <a href="https://www.iastate.edu/">Iowa State University</a> ·
  Advised by <a href="https://www.engineering.iastate.edu/people/profile/soumiks/">Prof. Soumik Sarkar</a>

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

I am a PhD student in the [Department of Mechanical Engineering](https://www.me.iastate.edu/) at **Iowa State University**, working in the [SCSLab](https://self-aware-complex-systems-lab.github.io/) under the supervision of [Prof. Soumik Sarkar](https://www.engineering.iastate.edu/people/profile/soumiks/).

My research lies at the intersection of **computer vision**, **multi-modal representation learning**, and **agricultural AI**. I am currently working on:

- **[CropCode](https://alloydas.github.io/CropCode/)** — inverse procedural modeling that recovers complete, editable 3D maize and sorghum plants from any mix of RGB, depth, and point clouds, even when neighbouring plants hide most of the target. Also releases the 30,000-plant **FieldScan** benchmark. [[arXiv](https://arxiv.org/abs/2612.13988)] [[Project page](https://alloydas.github.io/CropCode/)]
- **[Lighting-robust instance segmentation](https://alloydas.github.io/LCA-SAM/)** — extending SAM with a custom Lighting Convolutional Attention (LCA) module for robust segmentation under challenging illumination conditions. Accepted at **WACV 2027**. [[arXiv](https://arxiv.org/abs/2605.20436)] [[Project page](https://alloydas.github.io/LCA-SAM/)] [[Code](https://github.com/alloydas/LCA-SAM)]
- **[Seeing Seizures]({{ '/projects/15_project/' | relative_url }})** — a large-scale video vs. EEG deep-learning benchmark for automated rodent seizure detection and severity grading, built on 525 hours of synchronized recordings. [[arXiv](https://arxiv.org/abs/2610.22566)]

Previously, I was a Research Assistant at the [Computer Vision and Pattern Recognition Unit (CVPRU)](https://cvpru.isical.ac.in/), [Indian Statistical Institute, Kolkata](https://www.isical.ac.in/), supervised by [Prof. Umapada Pal](https://www.isical.ac.in/~umapada/). My work there focused on **scene text spotting**, **recognition**, and **editing** — resulting in publications at WACV 2024, WACV 2025, ICRA 2024, and ICPR 2024.

I am a peer reviewer for [*The Visual Computer*](https://www.springer.com/journal/371) and [*Scientific Reports*](https://www.nature.com/srep/) journals, and served as a reviewer for [IEEE INSTCon 2026]({{ '/assets/pdf/certificates/instcon2026_reviewer.pdf' | relative_url }}).

<h2><a href="{{ '/news/' | relative_url }}" style="color: inherit">News</a></h2>

{% include news.liquid limit=true %}

---

## Research at a Glance

<div class="row mt-3">
  <div class="col-sm-6" markdown="1">

**Publication Timeline**

```echarts
{
  "backgroundColor": "transparent",
  "tooltip": { "trigger": "axis" },
  "grid": { "left": "5%", "right": "5%", "bottom": "10%", "containLabel": true },
  "xAxis": {
    "type": "category",
    "data": [{% for y in site.data.pub_stats.years %}"{{ y.year }}"{% unless forloop.last %}, {% endunless %}{% endfor %}],
    "axisLabel": { "color": "#8a948f" }
  },
  "yAxis": {
    "type": "value",
    "name": "Papers",
    "minInterval": 1,
    "axisLabel": { "color": "#8a948f" }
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
            { "offset": 0, "color": "#2fa868" },
            { "offset": 1, "color": "#8fd14f" }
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
  "backgroundColor": "transparent",
  "tooltip": {},
  "radar": {
    "indicator": [
      { "name": "Computer Vision", "max": 10 },
      { "name": "Deep Learning", "max": 10 },
      { "name": "Multi-modal", "max": 10 },
      { "name": "Scene Text Spotting", "max": 10 },
      { "name": "Agricultural AI", "max": 10 },
      { "name": "3D Reconstruction", "max": 10 }
    ],
    "radius": "52%"
  },
  "series": [
    {
      "type": "radar",
      "data": [
        {
          "value": [9, 9, 8, 9, 7, 6],
          "name": "Expertise",
          "areaStyle": { "opacity": 0.25, "color": "#8fd14f" },
          "lineStyle": { "color": "#2fa868", "width": 2 },
          "itemStyle": { "color": "#0f7a4a" }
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
  "backgroundColor": "transparent",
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
      "itemStyle": { "borderRadius": 6, "borderColor": "rgba(255,255,255,0.6)", "borderWidth": 2 },
      "label": { "show": false },
      "emphasis": {
        "label": { "show": true, "fontSize": 13, "fontWeight": "bold" }
      },
      "data": [
        { "value": 5, "name": "WACV / ICRA / ICPR", "itemStyle": { "color": "#0f7a4a" } },
        { "value": 3, "name": "Journals (KBS / MTA / Eco. Inf.)", "itemStyle": { "color": "#1f6f8b" } },
        { "value": 4, "name": "ICDAR / ECML PKDD (LNCS)", "itemStyle": { "color": "#2fa868" } },
        { "value": 4, "name": "Preprints / Workshops", "itemStyle": { "color": "#b4530a" } },
        { "value": 4, "name": "IJPRAI / AIP / Springer series", "itemStyle": { "color": "#5b6b73" } }
      ]
    }
  ]
}
```

  </div>
</div>
