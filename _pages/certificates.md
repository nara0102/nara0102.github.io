---
layout: page
permalink: /certificates/
title: Certificates
nav: false
description: Verified certificates, internship credentials, and public-safe intellectual property records.
---

## Featured certificates

<section style="margin: 1.5rem 0; padding: 1.25rem; border: 1px solid #dee2e6; border-radius: 0.5rem;">
  <h3>Data Classification and Summarization — Student Developer Initiative</h3>
  <p><strong>Issuer:</strong> IBM SkillsBuild × Hacktiv8 &middot; <strong>Issued:</strong> July 2025</p>
  <p><a href="{{ '/assets/certificates/ibm-hacktiv8.pdf' | relative_url }}" target="_blank" rel="noopener">Open or download PDF certificate</a></p>
  <details>
    <summary>Preview certificate</summary>
    <iframe src="{{ '/assets/certificates/ibm-hacktiv8.pdf' | relative_url }}#view=FitH" title="IBM SkillsBuild x Hacktiv8 Certificate" style="display:block; width:100%; height:640px; margin-top:1rem; border:1px solid #dee2e6;"></iframe>
  </details>
</section>

<section style="margin: 1.5rem 0; padding: 1.25rem; border: 1px solid #dee2e6; border-radius: 0.5rem;">
  <h3>Official Certificate — Junior Data Scientist (MSIB VINIX7 Batch 2)</h3>
  <p><strong>Issuer:</strong> PT Inovasi Lentera Cipta Kreasi / PT Vinix Seven Aurum &middot; <strong>Issued:</strong> June 2025</p>
  <p><a href="{{ '/assets/certificates/msib-vinix7-junior-data-scientist.png' | relative_url }}" target="_blank" rel="noopener">Open full-size certificate</a></p>
  <img src="{{ '/assets/certificates/msib-vinix7-junior-data-scientist.png' | relative_url }}" alt="MSIB VINIX7 Junior Data Scientist Official Certificate" loading="lazy" style="display:block; max-width:100%; max-height:720px; width:auto; height:auto; margin-top:1rem; border-radius:0.25rem;">
</section>

<section style="margin: 1.5rem 0; padding: 1.25rem; border: 1px solid #dee2e6; border-radius: 0.5rem;">
  <h3>Certificate of Appreciation &amp; High Performance — Junior Data Scientist</h3>
  <p><strong>Issuer:</strong> PT Vinix Seven Aurum &middot; <strong>Issued:</strong> June 2025</p>
  <p><a href="{{ '/assets/certificates/vinix7-high-performance-appreciation.png' | relative_url }}" target="_blank" rel="noopener">Open full-size certificate</a></p>
  <img src="{{ '/assets/certificates/vinix7-high-performance-appreciation.png' | relative_url }}" alt="VINIX7 High Performance Appreciation Certificate" loading="lazy" style="display:block; max-width:100%; max-height:720px; width:auto; height:auto; margin-top:1rem; border-radius:0.25rem;">
</section>

## Intellectual property records (public-safe summary)

- **Registered Software Copyright (HKI):** SITANPAS — Directorate General of Intellectual Property (DJKI), Reg. No. `EC002026257783` *(Co-creator)*.
- **MSME Trademark Facilitation:** AMBESIA FISH (Class 29) — DJKI, Reg. No. `IDM001483911` *(Visual identity designer & registration facilitator for South Ambesia coastal MSMEs)*.

{% assign featured_files = "ibm-hacktiv8.pdf,msib-vinix7-junior-data-scientist.png,vinix7-high-performance-appreciation.png,README.md" | split: "," %}
{% assign extra_found = false %}
{% for certificate in site.static_files %}
  {% if certificate.path contains 'assets/certificates/' %}
    {% unless featured_files contains certificate.name %}
      {% unless extra_found %}
        <h2>Additional certificates</h2>
        {% assign extra_found = true %}
      {% endunless %}
      {% assign file_extension = certificate.extname | downcase %}
      <section style="margin: 1.5rem 0; padding: 1rem; border: 1px solid #dee2e6; border-radius: 0.5rem;">
        <h3>{{ certificate.basename | replace: '-', ' ' | replace: '_', ' ' }}</h3>
        <p><a href="{{ certificate.path | relative_url }}" target="_blank" rel="noopener">Open or download certificate</a></p>
        {% if file_extension == '.pdf' %}
          <details>
            <summary>Preview certificate</summary>
            <iframe src="{{ certificate.path | relative_url }}#view=FitH" title="{{ certificate.name | escape }}" style="display:block; width:100%; height:640px; margin-top:1rem; border:1px solid #dee2e6;"></iframe>
          </details>
        {% elsif file_extension == '.png' or file_extension == '.jpg' or file_extension == '.jpeg' %}
          <img src="{{ certificate.path | relative_url }}" alt="{{ certificate.name | escape }}" loading="lazy" style="display:block; max-width:100%; max-height:720px; width:auto; height:auto; margin-top:1rem; border-radius:0.25rem;">
        {% endif %}
      </section>
    {% endunless %}
  {% endif %}
{% endfor %}

<p><a href="{{ '/cv/' | relative_url }}">Back to CV</a></p>
