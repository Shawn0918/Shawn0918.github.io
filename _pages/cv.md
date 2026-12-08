---
layout: page
title: CV
permalink: /cv/
nav: true
nav_order: 6
redirect_from:
- /resume.html
description: Shisen Yue · Cognitive Science, Johns Hopkins University
---

<p><a href="mailto:{{ site.data.socials.email }}">{{ site.data.socials.email }}</a> · <a href="https://github.com/Shawn0918">GitHub</a> · Baltimore, Maryland</p>

## Education

{% include education.liquid %}

## Research interests

{{ site.data.academic.interests | join: '; ' }}.

## Publications

<div class="publications">
{% bibliography %}
</div>

## Research experience

### Doctoral research, Johns Hopkins University

**2024–present** · {{ site.data.academic.department }}<br>
Advisors: {% include advisors.liquid %}.

I study human language processing using computational models, with an interest in memory retrieval, linguistic representations, and the relationship between human comprehension and large language models.

### Research with William Schuler, The Ohio State University

**Began in April 2023** · Department of Linguistics

- Refactored a left-corner parser based on distributed associative memory to investigate ambiguity and surprisal effects in sentence comprehension.
- Processed naturalistic eye-tracking data from PROVO and GECO and conducted regression analyses using the ModelBlocks toolkit.
- Contributed to studies of language model size, training data, and the fit of surprisal estimates to human reading times.

### Undergraduate research, Shanghai Jiao Tong University

- **Conversational implicature (capstone, began September 2023).** Advised by Hai Hu; constructed a Chinese conversational dataset and evaluated language models' pragmatic understanding.
- **AI-generated essay detection (February–July 2023).** Advised by Hai Hu; extracted linguistic features and trained support vector machine detectors.
- **Event boundary perception (July 2022–March 2023).** Advised by Hui Chang; designed questionnaires and a video segmentation task to investigate Chinese aspect markers and event perception.
- **AI-chatbot discourse analysis (July 2021–January 2022).** Surveyed chatbot users and analyzed grammatical acceptability, discourse coherence, and pragmatic understanding.

## Teaching experience

{% include teaching.liquid %}

## Skills

- **Programming and research tools:** Python, C++, R, LaTeX, Hugging Face, Praat, SPSS, E-Prime.
- **Libraries:** PyTorch, NLTK, pandas, NumPy, scikit-learn.
- **Languages:** Mandarin (native), English (proficient), Spanish (DELE B1), Japanese (intermediate).

## Activities and service

- **Captain, interdepartmental soccer team (2022–2023):** led training sessions and coordinated match strategies.
- **Head of Contact Center, School Students Union (2021–2022):** coordinated fundraising and inter-college activities.
- **Volunteer English teacher, Chenxi Program (2021):** taught children at Hongmei No. 2 Primary School.

## Beyond research

Outside of research, I enjoy piano, pop and folk music, swimming, football, and strength training.

<details>
<summary>Earlier CV</summary>
<p>My <a href="{{ '/resources/Shisen_Yue.pdf' | relative_url }}">undergraduate-era CV (PDF)</a> is retained as an archive. It predates my PhD; the information on this page is current as of December 2026.</p>
</details>
