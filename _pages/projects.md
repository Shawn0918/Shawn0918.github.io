---
layout: page
title: projects
permalink: /projects/
nav: true
nav_order: 3
description: Research and course projects in language, cognition, and machine learning.
---

{% assign categories = 'Research,Course projects' | split: ',' %}
{% for category in categories %}
<h2>{{ category }}</h2>
<div class="row row-cols-1 row-cols-md-2">
{% assign projects = site.projects | where: 'category', category | sort: 'importance' %}
{% for project in projects %}
  <div class="col mb-4">
    <article class="card h-100 hoverable">
      <div class="card-body">
        <h3 class="card-title"><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h3>
        <p>{{ project.description }}</p>
        <p class="mb-0"><a href="{{ project.url | relative_url }}">Project details</a>{% if project.codeurl %} · <a href="{{ project.codeurl }}">Code</a>{% endif %}</p>
      </div>
    </article>
  </div>
{% endfor %}
</div>
{% endfor %}
