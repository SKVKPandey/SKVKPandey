<p align="center">
  <img src="assets/header.svg" alt="Hi, I'm Shashank" width="100%"/>
</p>

<p align="center">
  <sub>Full name: Shashank Kashyap Vijay Kumar Pandey · also known as SKVK Pandey</sub><br/><br/>
  <b>Founder & full-stack developer</b> · I build SaaS products, web platforms and applied AI and geospatial tools, and contribute to <a href="https://github.com/apache/fineract">Apache Fineract</a>.<br/>
  Founder of <a href="https://ansatzalgo.com">AnsatzAlgo Technologies</a>, which runs <a href="https://anzato.com">Anzato</a> (IT services) and <a href="https://viewlo.in">Viewlo</a> · BS Data Science @ IIT Madras · Delhi, India
</p>

<p align="center">
  <a href="https://anzato.com"><img src="https://img.shields.io/badge/Work%20with%20Anzato-anzato.com-F2B33D?style=for-the-badge&logo=googlecalendar&logoColor=white" alt="Work with Anzato"/></a>
  <a href="https://skvkpandey.com"><img src="https://img.shields.io/badge/Website-skvkpandey.com-111827?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website"/></a>
  <a href="https://www.linkedin.com/in/skvkpandey"><img src="https://img.shields.io/badge/LinkedIn-SKVK%20Pandey-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:contact@ansatzalgo.com"><img src="https://img.shields.io/badge/Email-contact%40ansatzalgo.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</p>

---

### 🚀 Selected work

| Project | What it is | Built with |
| --- | --- | --- |
| **[Building Safety Map](https://viewlo-risk-i7wciw.azurewebsites.net/)**<br/><sub>Viewlo Labs</sub> | Scores how likely 5.2M+ buildings across 8 Indian cities are to be damaged by heavy rain, flooding or an earthquake. 3D fly-ins and AI-written area guides. | Azure App Service · Azure OpenAI · Azure Maps · geospatial data |
| **[Viewlo](https://viewlo.in)**<br/><sub>Experimental product</sub> | 360° virtual tour platform: tour editor, AI panorama studio and map-based discovery for campuses, PGs, cafés and hotels. | Flask · SQLAlchemy · A-Frame / WebXR · Google Maps · Azure OpenAI |
| **[Lovecrafted](https://lovecrafted.store)**<br/><sub>Client · consumer web app</sub> | Interactive digital cards sent as a link: storefront, card creator, passcode-protected links and QR sharing. | React · TanStack Start · Supabase · Cloudflare Workers |
| **[T&A Global Group](https://www.taglobalgroup.com/)**<br/><sub>Client · consultancy</sub> | Got an unindexed homepage onto Google: 99.9K search impressions and 9,648 organic sessions in 16 months. | WordPress · technical SEO · GA4 |
| **[ESO](https://weareso.in/)**<br/><sub>Client · D2C brand</sub> | Custom Shopify storefront in Liquid with bundles, delivery logic and brand pages. | Shopify · Liquid |

### 🔓 Open source: Apache Fineract

I contribute to [Apache Fineract](https://github.com/apache/fineract), the open-source core banking platform behind Mifos X. My work is in [FSIP-6](https://issues.apache.org/jira/browse/FINERACT-2022): replacing native SQL built from strings with type-safe QueryDSL queries, so a renamed column breaks the build instead of a running system. Each change has to behave the same on PostgreSQL, MySQL and MariaDB.

<p align="center">
  <img src="assets/open-source.svg" alt="My pull requests to Apache Fineract, with lines changed and time to merge" width="100%"/>
</p>

<details>
<summary><b>How a migration goes from ticket to merge</b> (click to open)</summary>
<br/>

```mermaid
flowchart LR
    A[Claim the ticket on Jira] --> B[Rewrite the SQL as a QueryDSL query]
    B --> C[Unit tests: same SQL, same mapping]
    C --> D{PostgreSQL and MySQL<br/>give the same result?}
    D -- no --> B
    D -- yes --> E[PR with an AI-use disclosure]
    E --> F[Review by a committer]
    F --> G[Merged into develop]
```

</details>

### 🧪 Open code

| Repo | What it is |
| --- | --- |
| **[nse-stock-dashboard](https://github.com/SKVKPandey/nse-stock-dashboard)** | Streamlit dashboard for Indian stocks: index tiles, top gainers and losers, candlestick charts and a 30-day LSTM forecast that shows its own test error. |
| **[market-scripts](https://github.com/SKVKPandey/market-scripts)** | Market tools from 2023 to 2024: a stock news scraper, candlestick charts, and Fyers options and Google Sheets scripts. |
| **[evolutionary-algorithms](https://github.com/SKVKPandey/evolutionary-algorithms)** | A genetic algorithm and ant colony optimisation for the travelling salesman problem, written from scratch. |
| **[content-planner](https://github.com/SKVKPandey/content-planner)** | Flask app for planning social media posts on a calendar, with reminders when a post is due. |
| **[worldlabs-app](https://github.com/SKVKPandey/worldlabs-app)** | Flask app that generates World Labs Marble worlds from text, a 360° panorama or images, viewed in the browser. |
| **[sandbox-2021-2024](https://github.com/SKVKPandey/sandbox-2021-2024)** | About 30 small programs from my first years of coding. |

### 📊 Activity

<p align="center">
  <img src="assets/languages.svg" alt="My public repositories by main language" width="100%"/>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SKVKPandey/SKVKPandey/output/snake-dark.svg"/>
    <img alt="My GitHub contribution graph, animated" src="https://raw.githubusercontent.com/SKVKPandey/SKVKPandey/output/snake.svg" width="100%"/>
  </picture>
</p>

<sub>The cards and the contribution animation are rebuilt every week by a GitHub Action in this repo.</sub>

### 🤝 Working with me

Projects are contracted through **AnsatzAlgo Technologies Pvt. Ltd.**, a registered Indian company: fixed-scope quotes, an NDA before work starts, W-8BEN-E on file for US clients, and you own the code and every account. Working hours overlap US mornings. Start at **[anzato.com](https://anzato.com)**.

### 🧰 Tech I work with

<details open>
<summary><b>Languages</b></summary>
<br/>
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white"/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white"/>
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"/>
<img src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white"/>
<img src="https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white"/>
</details>

<details open>
<summary><b>Java and databases</b> (Apache Fineract)</summary>
<br/>
<img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white"/>
<img src="https://img.shields.io/badge/QueryDSL-0769AD?style=flat-square"/>
<img src="https://img.shields.io/badge/JUnit%205-25A162?style=flat-square&logo=junit5&logoColor=white"/>
<img src="https://img.shields.io/badge/Mockito-78A641?style=flat-square"/>
<img src="https://img.shields.io/badge/Gradle-02303A?style=flat-square&logo=gradle&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/MySQL%20%2F%20MariaDB-4479A1?style=flat-square&logo=mysql&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white"/>
</details>

<details>
<summary><b>Web and backend</b></summary>
<br/>
<img src="https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white"/>
<img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white"/>
<img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB"/>
<img src="https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white"/>
<img src="https://img.shields.io/badge/A--Frame%20%2F%20WebXR-EF2D5E?style=flat-square&logo=aframe&logoColor=white"/>
<img src="https://img.shields.io/badge/Shopify-7AB55C?style=flat-square&logo=shopify&logoColor=white"/>
<img src="https://img.shields.io/badge/WordPress-21759B?style=flat-square&logo=wordpress&logoColor=white"/>
</details>

<details>
<summary><b>Data and AI</b></summary>
<br/>
<img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white"/>
<img src="https://img.shields.io/badge/Azure%20OpenAI-412991?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTEwIDIuNSAxMS45IDguMSAxNy41IDEwIDExLjkgMTEuOSAxMCAxNy41IDguMSAxMS45IDIuNSAxMCA4LjEgOC4xWiIvPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0xOC41IDEzLjUgMTkuNCAxNi4xIDIyIDE3IDE5LjQgMTcuOSAxOC41IDIwLjUgMTcuNiAxNy45IDE1IDE3IDE3LjYgMTYuMVoiLz48L3N2Zz4K&logoColor=white"/>
<img src="https://img.shields.io/badge/Geospatial%20data-2E7D32?style=flat-square&logo=openstreetmap&logoColor=white"/>
</details>

<details>
<summary><b>Cloud and tools</b></summary>
<br/>
<img src="https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTYuNSAxOUE0LjUgNC41IDAgMCAxIDUuNiAxMC4xIDYuNSA2LjUgMCAwIDEgMTguMSA4LjYgNS4yIDUuMiAwIDAgMSAxNy41IDE5SDYuNVoiLz48L3N2Zz4K&logoColor=white"/>
<img src="https://img.shields.io/badge/Cloudflare%20Workers-F38020?style=flat-square&logo=cloudflare&logoColor=white"/>
<img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"/>
<img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white"/>
</details>

### 🌱 Right now

- Migrating native SQL to type-safe QueryDSL queries in **Apache Fineract**
- Taking on SaaS, web and AI projects through **Anzato**: [get in touch](https://anzato.com)
- Studying data science and machine learning at **IIT Madras**
- Posting short videos on SaaS, web development, SEO and GEO on [LinkedIn](https://www.linkedin.com/in/skvkpandey)

<details>
<summary><b>🧭 How I got here</b> (click to open)</summary>
<br/>

```mermaid
timeline
    2021 : First Python apps with KivyMD (calculator, QR generator)
    2022 : Computer vision and data visualisation projects
         : Hacktoberfest, first PRs merged in TheAlgorithms/Python, free-programming-books and meilisearch
    2023 : Android app for Enactus ARSD
         : Evolutionary algorithms from scratch
    2024 : B.Sc. Physical Science with Electronics, University of Delhi
         : Founded AnsatzAlgo Technologies
    2026 : Building Safety Map on Azure
         : Contributing to Apache Fineract
```

</details>

### 🎓 Background

B.Sc. Physical Science with Electronics, University of Delhi · BS in Data Science & Applications, IIT Madras (ongoing)

---

<p align="center"><i>Venture and adventure are the reasons to live.</i> ✨</p>
