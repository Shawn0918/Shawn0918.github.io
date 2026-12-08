---
layout: page
title: essays
permalink: /essays/
nav: true
nav_order: 5
description: Selected writing from my undergraduate coursework in linguistics and
  cognition.
---

{% assign essays = site.essays | sort: 'date' | reverse %}
{% for essay in essays %}
<article class="mb-4">
  <h2><a href="{{ essay.url | relative_url }}">{{ essay.title }}</a></h2>
  <p>{{ essay.date | date: '%B %Y' }}</p>
  <p>{{ essay.content | split: '[Read the full essay]' | first | strip_html | truncatewords: 42 }}</p>
</article>
{% endfor %}
