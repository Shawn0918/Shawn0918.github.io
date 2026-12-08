---
layout: page
title: teaching
permalink: /teaching/
nav: true
nav_order: 4
description: Teaching experience and selected graduate coursework.
---

## Teaching assistantships

{% include teaching.liquid %}

## Selected PhD coursework

My graduate coursework in the {{ site.data.academic.department }} includes:

{% for course in site.data.academic.coursework %}
- {{ course }}
{% endfor %}
