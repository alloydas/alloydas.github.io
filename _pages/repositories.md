---
layout: page
permalink: /repositories/
title: Repositories
description: Open-source code from my papers and projects. Every repository below goes with a publication or a working tool.
nav: true
nav_order: 4
---

{% assign repos = site.data.repositories.showcase %}
{% assign user = site.data.repositories.github_users | first %}
{% assign themes = repos | map: "theme" | uniq %}
{% assign with_paper = repos | where_exp: "r", "r.paper" | size %}

<div class="pj">

  <!-- GitHub profile -->
  <div class="rp-profile">
    <img src="https://github.com/{{ user }}.png?size=160" alt="GitHub avatar of {{ user }}" width="72" height="72" loading="lazy">
    <div class="rp-profile-id">
      <span class="cvm-eyebrow">GitHub</span>
      <h2>@{{ user }}</h2>
    </div>
    <div class="pj-links">
      <a class="pj-btn primary" href="https://github.com/{{ user }}" target="_blank" rel="noopener"><i class="fa-brands fa-github"></i> Follow on GitHub</a>
      <a class="pj-btn" href="https://github.com/{{ user }}?tab=repositories" target="_blank" rel="noopener">All repositories <span aria-hidden="true">↗</span></a>
    </div>
  </div>

  <div class="pj-stats">
    <div><span class="n">{{ repos | size }}</span><span class="l">featured repositories</span></div>
    <div><span class="n">{{ with_paper }}</span><span class="l">tied to a paper</span></div>
    <div><span class="n">{{ themes | size }}</span><span class="l">research themes</span></div>
  </div>

  <section class="pj-all">
    <div class="pj-all-head">
      <div class="pj-filters" role="group" aria-label="Filter repositories by theme">
        <button type="button" class="pj-chip active" data-filter="all">All</button>
        {% for t in themes %}
          <button type="button" class="pj-chip" data-filter="{{ t | slugify }}">{{ t }}</button>
        {% endfor %}
      </div>
    </div>

    <div class="pj-grid">
      {% for r in repos %}
        {% assign name = r.repo | split: "/" | last %}
        <article class="pj-card rp-card" data-theme="{{ r.theme | slugify }}">
          <div class="pj-card-body">
            <div class="rp-top">
              <i class="fa-solid fa-book-bookmark" aria-hidden="true"></i>
              <a class="rp-name" href="https://github.com/{{ r.repo }}" target="_blank" rel="noopener">{{ name }}</a>
              <img class="rp-stars" src="https://img.shields.io/github/stars/{{ r.repo }}?style=flat&label=%E2%98%85&color=2fa868" alt="GitHub stars for {{ r.repo }}" loading="lazy">
            </div>
            <h3>{{ r.title }}</h3>
            <p>{{ r.description }}</p>
            <div class="pj-meta">
              <span class="pj-venue">{{ r.venue }}</span>
              <span class="pj-theme">{{ r.theme }}</span>
              <span class="rp-lang"><span class="rp-lang-dot rp-{{ r.language | slugify }}"></span>{{ r.language }}</span>
            </div>
            <div class="pj-links">
              <a class="pj-btn primary" href="https://github.com/{{ r.repo }}" target="_blank" rel="noopener"><i class="fa-brands fa-github"></i> Code</a>
              {% if r.paper %}
                <a class="pj-btn" href="{{ r.paper }}" target="_blank" rel="noopener"><i class="fa-regular fa-file-lines"></i> Paper</a>
              {% endif %}
              {% if r.project_page %}
                <a class="pj-btn" href="{{ r.project_page }}" target="_blank" rel="noopener">Project page <span aria-hidden="true">↗</span></a>
              {% endif %}
              {% if r.demo %}
                <a class="pj-btn" href="{{ r.demo }}" target="_blank" rel="noopener">Live demo <span aria-hidden="true">↗</span></a>
              {% endif %}
            </div>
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
