---
layout: about
title: about
permalink: /
subtitle: Informatics Engineering Student at Tadulako University · AI Research Assistant · KKN-T Team Leader · Software Engineering, Data Science & UI/UX

profile:
  align: right
  image: me.png
  image_circular: false
  more_info: >
    <p><a href="mailto:lukmankkin@gmail.com">lukmankkin@gmail.com</a></p>
    <p>ORCID: <a href="https://orcid.org/0009-0009-2011-2724" target="_blank" rel="noopener noreferrer">0009-0009-2011-2724</a></p>
    <p>Palu City, Central Sulawesi, Indonesia</p>

selected_papers: false
social: true

announcements:
  enabled: false

latest_posts:
  enabled: false
---

{% assign same_as = '' | split: ',' %}
{% capture github_url %}https://github.com/{{ site.data.socials.github_username }}{% endcapture %}
{% assign same_as = same_as | push: github_url %}
{% capture orcid_url %}https://orcid.org/{{ site.data.socials.orcid_id }}{% endcapture %}
{% assign same_as = same_as | push: orcid_url %}
{% capture linkedin_url %}https://www.linkedin.com/in/{{ site.data.socials.linkedin_username }}{% endcapture %}
{% assign same_as = same_as | push: linkedin_url %}
{% capture scholar_url %}https://scholar.google.com/citations?user={{ site.data.socials.scholar_userid }}{% endcapture %}
{% assign same_as = same_as | push: scholar_url %}
{% capture researchgate_url %}https://www.researchgate.net/profile/{{ site.data.socials.research_gate_profile }}{% endcapture %}
{% assign same_as = same_as | push: researchgate_url %}
{% capture kaggle_url %}https://www.kaggle.com/{{ site.data.socials.kaggle_id }}{% endcapture %}
{% assign same_as = same_as | push: kaggle_url %}
{% assign person_name = site.first_name | append: ' ' | append: site.last_name %}

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": {{ person_name | jsonify }},
  "url": {{ site.url | append: '/' | jsonify }},
  "description": {{ site.description | jsonify }},
  "jobTitle": "AI Research Assistant",
  "affiliation": {
    "@type": "CollegeOrUniversity",
    "name": "Universitas Tadulako",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "Palu",
      "addressCountry": "ID"
    }
  },
  "sameAs": {{ same_as | jsonify }}
}
</script>

I am an Informatics Engineering undergraduate at **Tadulako University**, in the Department of Information Technology, Faculty of Engineering. I entered in 2022 and am completing my thesis and journal manuscript revisions as I work toward my **Bachelor of Computer Science (S.Kom.)** degree.

My interests span **software engineering, machine learning and data science, human-computer interaction (HCI/UI/UX), and IoT-enabled web systems**. I am interested in applying technology to practical needs in maritime communities and public services.

## Research and project experience

For the **Pemberdayaan Desa Binaan (PDB)** programme in Desa Ambesia Selatan, I serve as a **Research Assistant** to Principal Investigator **Ir. Dr. Yuli Asmi Rahman, S.T., M.Eng.**, and as **Ketua Unit (Student Team Leader)** for the Thematic Community Service (KKN-T) team. I coordinate student activities and help connect research, technical implementation, and community participation. My work includes SITANPAS web and IoT coordination, development and introduction of the **Ambesia Fish** identity, visual communication, and intellectual-property registration support. [Explore the SITANPAS project](https://nara0102.github.io/projects/1_project/).

I have also worked as a **Junior Data Scientist Intern** through the MSIB programme and completed a school internship supporting IT and administrative work at the **North Morowali Communication and Informatics Office**.

For **PATABA (Portal Aset Tanah Pemerintah Daerah)**, an independent four-person student team initiative developed for regional government land asset administration (**BPKAD Kota Palu**), I served as **Lead Software Engineer**. I built the functional web prototype using **Django**, integrating interactive **ApexCharts** visualizations and automated PDF reporting to streamline asset tracking workflows. [View the PATABA project summary](https://nara0102.github.io/projects/2_project/).

I use this site to share my academic work, research, and project outputs. For academic or professional inquiries, contact me at [lukmankkin@gmail.com](mailto:lukmankkin@gmail.com) or connect with me on [LinkedIn](https://www.linkedin.com/in/lukman-hakim-1nrv/) and [GitHub](https://github.com/nara0102).
