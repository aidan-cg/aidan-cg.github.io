---
permalink: /
layout: editorial
title: Aidan Gleich
author_profile: false
redirect_from:
  - /about/
  - /about.html
artwork: /images/marine_landscape.jpg
artwork_style: dark
artwork_alt: A sailboat off a rocky shore beneath green coastal hills
artwork_credit:
---

<header class="introduction">
  <div class="portrait-header portrait-header--{{ page.artwork_style | default: 'fade' | escape }}">
    <figure class="artwork">
      <img src="{{ page.artwork | relative_url }}" alt="" width="2421" height="1146" fetchpriority="high">
      {% if page.artwork_credit %}<figcaption>{{ page.artwork_credit | escape }}</figcaption>{% endif %}
    </figure>
    <div class="introduction-copy">
      <h1>{{ site.author.name | escape }}</h1>
      <p class="affiliation">PhD candidate in Statistical Science<br>Duke University</p>
      <p class="lead">My research centers on the design and use of advanced sampling algorithms for generative modeling and sequential decision making.</p>
      <div class="link-row">
        <a href="mailto:{{ site.author.email }}">Email</a>
        <a href="{{ '/files/cv.pdf' | relative_url }}">CV</a>
        <a href="{{ site.author.googlescholar | escape }}">Google Scholar</a>
        <a href="{{ page.artwork | relative_url }}" aria-label="View full artwork: {{ page.artwork_alt | escape }}">View artwork</a>
      </div>
    </div>
  </div>
</header>

<section class="editorial-section about-section" id="about" aria-labelledby="about-heading">
  <h2 id="about-heading">About</h2>
  <div class="biography">
    <figure class="bio-portrait">
      <img src="{{ '/images/tetons-portrait.jpg' | relative_url }}" alt="Aidan with a backpack in front of a mountain range" width="2316" height="3088">
      <figcaption>In the Tetons</figcaption>
    </figure>
    <div class="bio-copy">
      <p>I work on statistical and machine learning methodology for high-dimensional data, where difficulties arise from complex dependency structures. Examples include sampling/generative modeling (diffusion models, sequential Monte Carlo) and adaptive experimentation (multi-armed bandits on graphs, gene regulatory networks).</p>
      <p>I have significant experience with the implementation of such algorithms on high-performance computing clusters.</p>
      <p>Before arriving at Duke, I worked as a Senior Research Analyst at the Federal Reserve Bank of New York. There, I contributed to the development of SMC.jl and DSGE.jl, open-source Julia packages for estimating large state-space models using sequential Monte Carlo.</p>
      <p>Outside of research, I enjoy playing pool, soccer, and supporting the Minnesota Timberwolves.</p>
    </div>
  </div>
</section>

<section class="editorial-section" id="work" aria-labelledby="work-heading">
  <div class="section-heading">
    <h2 id="work-heading">Selected Work</h2>
    <a href="{{ '/publications/' | relative_url }}">All publications</a>
  </div>
  {% assign selected = site.publications | where: "selected", true | sort: "date" | reverse %}
  <ul class="work-list">
    {% for paper in selected %}
    <li>
      <p class="label work-meta">{{ paper.venue | escape }} <span>{{ paper.year }}</span></p>
      <h3><a href="{{ paper.url | relative_url }}">{{ paper.title | escape }}</a></h3>
      <p class="work-authors">{{ paper.authors_html }}</p>
      {% if paper.paperurl %}<a class="paper-link" href="{{ paper.paperurl | relative_url }}">Read paper<span class="visually-hidden"> — {{ paper.title | escape }}</span></a>{% endif %}
    </li>
    {% endfor %}
  </ul>
</section>
