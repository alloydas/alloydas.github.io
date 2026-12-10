---
layout: page
permalink: /publications/
title: Publications
description: >
  Below is a list of my research publications. My earlier work at the Indian Statistical
  Institute focused on scene text understanding — detection, recognition, and editing.
  My current work at Iowa State University explores multi-modal representation learning
  and AI for agricultural and biological sciences. Feel free to reach out if you have
  questions about any of the papers.
nav: true
nav_order: 2
---
<!-- _pages/publications.md -->

{% assign cite_total = 0 %}
{% for p in site.data.citations.papers %}
  {% assign cite_total = cite_total | plus: p[1].citations %}
{% endfor %}
{% assign first_year = site.data.pub_stats.years | first %}

<div class="pj-stats pj-stats-4">
  <div><span class="n">{{ site.data.pub_stats.total }}</span><span class="l">publications</span></div>
  <div><span class="n">{{ site.data.pub_stats.first_author }}</span><span class="l">first-author papers</span></div>
  <div><span class="n">{{ cite_total }}</span><span class="l">citations (Scholar)</span></div>
  <div><span class="n">{{ first_year.year }}</span><span class="l">first paper</span></div>
</div>

<p class="pub-legend">
  <span class="pub-key conf">Conference</span>
  <span class="pub-key jour">Journal</span>
  <span class="pub-key pre">Preprint</span>
  <span class="pub-key ser">Book series</span>
</p>

<!-- Bibsearch Feature -->

{% include bib_search.liquid %}

<div class="publications pubs-modern">

{% bibliography %}

</div>
