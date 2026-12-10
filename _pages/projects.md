---
layout: page
title: Projects
permalink: /projects/
description: Research on perception that holds up in the real world, from crop rows and neuroscience labs to street scenes and handwritten notes.
nav: true
nav_order: 3
---

{% assign all_projects = site.projects | sort: "importance" %}
{% assign featured = all_projects | where: "featured", true %}
{% assign others = all_projects | where_exp: "p", "p.featured != true" %}
{% assign themes = all_projects | map: "theme" | uniq %}

<div class="pj">

  <!-- At a glance -->
  <div class="pj-stats">
    <div><span class="n">{{ all_projects | size }}</span><span class="l">projects</span></div>
    <div><span class="n">{{ themes | size }}</span><span class="l">research themes</span></div>
    <div><span class="n">{{ site.data.pub_stats.total }}</span><span class="l">publications</span></div>
  </div>

  <!-- Featured papers -->
  <section class="pj-featured">
    <h2 class="pj-h">Featured papers</h2>
    {% for p in featured %}
      {% if p.redirect %}{% assign href = p.redirect %}{% else %}{% assign href = p.url | relative_url %}{% endif %}
      <article class="pj-feature{% cycle '', ' flip' %}">
        <a class="pj-feature-media" href="{% if p.project_page %}{{ p.project_page }}{% else %}{{ p.url | relative_url }}{% endif %}"{% if p.project_page %} target="_blank" rel="noopener"{% endif %} aria-label="{{ p.title }}">
          {% include figure.liquid loading="eager" path=p.img alt=p.title sizes="(min-width: 930px) 520px, 95vw" %}
        </a>
        <div class="pj-feature-body">
          <div class="pj-meta">
            <span class="pj-venue">{{ p.venue }}</span>
            <span class="pj-theme">{{ p.theme }}</span>
          </div>
          <h3><a href="{{ href }}">{{ p.title }}</a></h3>
          <p class="pj-tagline">{{ p.tagline | default: p.description }}</p>
          {% include project_links.liquid p=p %}
        </div>
      </article>
    {% endfor %}
  </section>

  <!-- All other projects -->
  <section class="pj-all">
    <div class="pj-all-head">
      <h2 class="pj-h">More projects</h2>
      <div class="pj-filters" role="group" aria-label="Filter projects by theme">
        <button type="button" class="pj-chip active" data-filter="all">All</button>
        {% for t in themes %}
          {% assign n = others | where: "theme", t | size %}
          {% if n > 0 %}
            <button type="button" class="pj-chip" data-filter="{{ t | slugify }}">{{ t }}</button>
          {% endif %}
        {% endfor %}
      </div>
    </div>

    <div class="pj-grid">
      {% for p in others %}
        {% if p.redirect %}{% assign href = p.redirect %}{% else %}{% assign href = p.url | relative_url %}{% endif %}
        <article class="pj-card" data-theme="{{ p.theme | slugify }}">
          <a class="pj-card-media" href="{{ href }}" aria-label="{{ p.title }}">
            {% include figure.liquid loading="lazy" path=p.img alt=p.title sizes="(min-width: 930px) 300px, 95vw" %}
          </a>
          <div class="pj-card-body">
            <div class="pj-meta">
              <span class="pj-venue">{{ p.venue }}</span>
              <span class="pj-theme">{{ p.theme }}</span>
            </div>
            <h3><a href="{{ href }}">{{ p.title }}</a></h3>
            <p>{{ p.description }}</p>
            {% include project_links.liquid p=p %}
          </div>
        </article>
      {% endfor %}
    </div>

  </section>
</div>

<script>
  (function () {
    var chips = document.querySelectorAll(".pj-chip");
    var cards = document.querySelectorAll(".pj-card");
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        chips.forEach(function (c) {
          c.classList.toggle("active", c === chip);
        });
        cards.forEach(function (card) {
          card.hidden = f !== "all" && card.getAttribute("data-theme") !== f;
        });
      });
    });
  })();
</script>
