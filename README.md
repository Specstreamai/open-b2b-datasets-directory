# Open B2B Datasets Directory (SpecStream)

The live directory of **20.75M+ verified CSV and Excel commercial datasets** in clean English at [specstream.ai/data](https://specstream.ai/data), plus **105 free CC BY 4.0 basic CSV datasets** (zero PII, open attribution) at [specstream.ai/datasets](https://specstream.ai/datasets) and our **15,037 page searchable static catalog** at [specstream.github.io](https://specstream.github.io/).

Every commercial dataset is built from primary public registers, SEC EDGAR filings, federal procurement portals, DNS and SaaS trust centers, clinical and healthcare registries, and verified business websites with a direct source URL on every row.

Every dataset downloads instantly in USD ($15 for up to 500 rows, $49 for 501 to 25,000 rows, $79 for over 25,000 rows via Card, PayPal, Apple Pay, Google Pay, or Link, no account required), or is queried directly over MCP (`https://api.specstream.ai/mcp`), NLWeb (`https://specstream.ai/ask`), and keyless catalog search (`https://specstream.ai/v1/data/lists/search`).

![Datasets](https://img.shields.io/badge/ready%20lists-20.75M%2B-green) ![Open CSVs](https://img.shields.io/badge/CC%20BY%204.0%20CSVs-105-blue) ![Pricing](https://img.shields.io/badge/USD-$15%20%7C%20$49%20%7C%20$79-orange) ![Updated](https://img.shields.io/badge/updated-December%2012%2C%202026-lightgrey)

## Open Access Hubs and Research Mirrors

| Surface | URL | Contents |
| --- | --- | --- |
| Open Dataset Catalog (CC BY 4.0) | [specstream.ai/datasets](https://specstream.ai/datasets) | 105 free downloadable basic CSV datasets (zero PII, attribution license) |
| Static Dataset Catalog (15,037 Pages) | [specstream.github.io](https://specstream.github.io/) | Searchable HTML catalog covering core registries and Tier 1 Pro verticals |
| Free Basic CSV Index (GitHub Pages) | [specstream.github.io/free-datasets.html](https://specstream.github.io/free-datasets.html) | Direct download index for all 105 CC BY 4.0 basic CSVs |
| Original Market Reports (12,079 Reports) | [specstream.ai/reports](https://specstream.ai/reports) | Primary source statistical breakdowns backed by live CSVs |
| Harvard Dataverse Benchmark | [doi:10.7910/DVN/5JCJEJ](https://doi.org/10.7910/DVN/5JCJEJ) | SaaS Subprocessor Disclosure Benchmark across 10,613 Trust Centers |
| Hugging Face Catalog Parquet | [SpecStreamAI/pure-gold-2026-catalog-index](https://huggingface.co/datasets/SpecStreamAI/pure-gold-2026-catalog-index) | Structured Parquet catalog index |

## Flagship Commercial Hubs (Instant USD CSV and Excel Download)

| Vertical | Hub URL | Pricing (USD) |
| --- | --- | --- |
| Global Local Businesses and Categories | [specstream.ai/data/businesses](https://specstream.ai/data/businesses) | $15, $49, or $79 |
| SaaS Subprocessors and Trust Centers | [specstream.ai/data/subprocessors](https://specstream.ai/data/subprocessors) | $15, $49, or $79 |
| Companies Using Software and Cloud Tech | [specstream.ai/data/companies-using](https://specstream.ai/data/companies-using) | $15, $49, or $79 |
| SEC Registered Investment Advisers (Form ADV) | [specstream.ai/data/investment-advisers](https://specstream.ai/data/investment-advisers) | $15, $49, or $79 |
| SEC Private Funds (PE, VC, Hedge Funds) | [specstream.ai/data/private-funds](https://specstream.ai/data/private-funds) | $15, $49, or $79 |
| SEC Form D Funded Startups | [specstream.ai/data/form-d](https://specstream.ai/data/form-d) | $15, $49, or $79 |
| Global B2B Verified Corporate Emails (Pro) | [specstream.ai/data/global-b2b-verified-emails-pro-lists](https://specstream.ai/data/global-b2b-verified-emails-pro-lists) | $15, $49, or $79 |
| Global Verified Business Phones (Pro) | [specstream.ai/data/global-business-phones-pro-lists](https://specstream.ai/data/global-business-phones-pro-lists) | $15, $49, or $79 |
| Global SaaS Buyer Intent (Pro) | [specstream.ai/data/global-saas-buyer-intent-pro-lists](https://specstream.ai/data/global-saas-buyer-intent-pro-lists) | $15, $49, or $79 |
| US New Healthcare Providers (NPI) | [specstream.ai/data/new-health-providers](https://specstream.ai/data/new-health-providers) | $15, $49, or $79 |
| US Hiring and H1B Employers | [specstream.ai/data/hiring](https://specstream.ai/data/hiring) | $15, $49, or $79 |
| Retail Brand Store Locations | [specstream.ai/data/store-locations](https://specstream.ai/data/store-locations) | $15, $49, or $79 |
| US FMCSA Trucking Carriers and Fleets | [specstream.ai/data/carriers](https://specstream.ai/data/carriers) | $15, $49, or $79 |
| US Federal Awards and Expiring Contracts | [specstream.ai/data/federal-awards](https://specstream.ai/data/federal-awards) | $15, $49, or $79 |
| US Business Registrations and Licenses | [specstream.ai/data/business-registrations](https://specstream.ai/data/business-registrations) | $15, $49, or $79 |
| US Foundations and IRS 501(c)(3) Nonprofits | [specstream.ai/data/funders](https://specstream.ai/data/funders) | $15, $49, or $79 |

## Contents

- [Search every ready list](#search-every-ready-list)
- [The catalog](#the-catalog)
- [Download, prices and the Monthly Pro Pass](#download-prices-and-the-monthly-pro-pass)
- [Use it from an AI assistant over MCP](#use-it-from-an-ai-assistant-over-mcp)
- [Related open data](#related-open-data)

## Search every ready list

The list search needs no key and costs nothing. It answers with each matching list's title, row count, price and page:

```bash
curl "https://api.specstream.ai/v1/data/lists/search?q=starbucks&limit=5"
```

```json
{"lists": [{"family": "store-locations", "title": "Starbucks locations in the United States", "page": "/data/store-locations/brand/starbucks", "rows": 16571, "price_usd": 49}]}
```

The same search from the command line, standard library only (Python 3.9 or newer):

```bash
python3 specstream_datasets.py search "mattress manufacturers brazil"
python3 specstream_datasets.py search "eu tenders construction" --limit 10 --csv results.csv
python3 specstream_datasets.py families            # the catalog in this repository
python3 specstream_datasets.py preview /data/tenders   # the first rows a page shows, as Markdown
```

Every page also has a Markdown twin for agents and scripts: add `.md` to any `specstream.ai/data` address, such as [specstream.ai/data/tenders.md](https://specstream.ai/data/tenders.md).

## The catalog

Counts were read from the live catalog on December 12, 2026. **Lists** is the number of ready lists in the family, **Rows** the size of its largest list. Each family name links to its page on specstream.ai.

### Companies and funding

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Form D filings](https://specstream.ai/data/form-d) | Every US company that filed a Form D since January 3, 2023: 54,879 operating companies on these pages, by week, state and industry. The whole file under the data licence holds 44,174 filings by operating companies, filed since... | 1,616 | 44,174 |  |
| [What local businesses offer](https://specstream.ai/data/business-traits) | Local businesses by what their own websites say they offer, with the words and the page they were read on. | 1,055 | 424 | 4,727 |
| [Businesses by kind and place](https://specstream.ai/data/businesses) | Businesses by kind in each country, region and city, with their websites, from the Overture Maps places data. | 63,713 | 217,643 | 164,844 |
| [Company lists](https://specstream.ai/data/companies) | Lists of companies that answer one buyer's question each, every row checked against the page it was found on. | 1,654 | 30 | 3,597 |
| [Companies across public registers](https://specstream.ai/data/company) | One page per company that appears in two or more public registers: Form D funding, OSHA inspections, federal contracts, recalls, layoffs, H1B hiring and more, each record linked to its source. |  |  | 77,017 |
| [Companies hiring now, by role and place](https://specstream.ai/data/hiring-now) | Companies with open job postings for each role in each country and city, with the job title and the day it was posted. | 95 | 860 | 156 |
| [Investors](https://specstream.ai/data/investors) | Venture capital, private equity, hedge fund, real estate and credit firms by state, country, city and size, with websites. | 235 | 6,759 | 235 |
| [Businesses from their own websites, by kind and place](https://specstream.ai/data/web-businesses) | Businesses of each kind in each country and city, with the name, phone, opening hours, price range and description they state on their own websites. | 396 | 982 | 446 |

### Government money

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Federal grants](https://specstream.ai/data/grants) | 1,081 open and forecast opportunities, by agency, category, who can apply and deadline. From Grants.gov, every morning. | 108 | 1,081 |  |
| [Federal contracts](https://specstream.ai/data/contracts) | 6,741 open opportunities on SAM.gov, by industry, state, set aside and agency. Every morning. | 149 | 6,741 |  |
| [Open federal contracts by set aside, agency and deadline](https://specstream.ai/data/open-contracts) | Open SAM.gov contract opportunities by set aside program and industry or state, by agency and NAICS code, and by response deadline, each with a live count and links to the official notices. | 415 | 5,574 | 876 |

### Rules and compliance

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Federal rules](https://specstream.ai/data/federal-rules) | 13,147 rules and proposed rules since January 2, 2024, with 174 open for comment, by agency, topic and month. From the Federal Register, every morning. | 477 | 13,147 |  |

### Organizations

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Nonprofits](https://specstream.ai/data/nonprofits) | 1,983,169 US nonprofits by state, city and cause, with revenue and assets. From the IRS register of exempt organizations. | 35,000 | 204,755 |  |
| [Nonprofit organizations and their finances](https://specstream.ai/data/nonprofit-organizations) | Every US tax exempt organization that files financial data with the IRS: revenue, expenses and assets by year from its Form 990, 990 EZ or 990 PF. |  |  | 742,891 |

### Banks and finance

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Bank failures](https://specstream.ai/data/bank-failures) | Every US bank failure since 1934, 3,526 in all, by year, state and acquiring bank. From the FDIC, every morning. | 122 | 4,119 |  |
| [Private funds](https://specstream.ai/data/private-funds) | Every private fund that SEC registered and exempt reporting advisers report in Form ADV: hedge, private equity, venture capital and real estate funds with gross assets, owners, minimum investment, auditor, custodian and... | 43,711 | 126,391 | 168,493 |

### Software

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Open source repositories](https://specstream.ai/data/repositories) | 3,186 repositories on GitHub by topic and language, with stars, license and last push. |  |  |  |

### Local business

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Local businesses](https://specstream.ai/data/places) | 18,110 local businesses by category and city, each with its rating, reviews and website. From SpecStream's own reads of their Google Maps listings. |  |  |  |

### Compare

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Compare](https://specstream.ai/data/compare) | SpecStream side by side with other data, search and web data vendors, and the alternatives to each. |  |  | 607 |

### Sites

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Site data](https://specstream.ai/data/sites) | The records SpecStream returns from public websites, with a real example read from each site. |  |  | 120 |

### More data

| Family | What it holds | Lists | Rows | Pages |
|---|---|---:|---:|---:|
| [Agencies](https://specstream.ai/data/agencies) | Shopify Plus, SEO, martech, paid media, and payments agencies ranked by web authority with linking sites, web server, and published role emails. | 9 | 278 | 9 |
| [AI adoption](https://specstream.ai/data/ai-adoption) | Companies adopting AI subprocessors and AI infrastructure in production, verified from public trust centers and joined with web authority and role emails. | 134 | 3,232 | 134 |
| [Federal contract awards](https://specstream.ai/data/federal-awards) | Every federal prime contract award by recipient, NAICS code and agency, with the winner, the agency and the value. | 50,121 | 244,868 | 124,602 |
| [France business notices (BODACC)](https://specstream.ai/data/france-business-notices) | Official French business announcements (BODACC) of the last 12 months: new companies, business sales, insolvency proceedings, changes and account filings by region, department, town and kind of notice. Source DILA, Licence... | 3,611 | 229,250 | 1,616 |
| [Building permits](https://specstream.ai/data/building-permits) | Building permits issued by city, county and state portals in the last 24 months, with the address, work, value and contractor, updated each morning. | 17,441 | 243,413 | 22,108 |
| [New business licenses](https://specstream.ai/data/business-licenses) | New business licenses and permits from city and state portals in the last 24 months, with the business, license type and address, updated each morning. | 6,782 | 245,821 | 104,188 |
| [New business registrations](https://specstream.ai/data/business-registrations) | New companies registered with state and city registries in the last 24 months, with the entity type, number and address, updated each morning. | 5,869 | 248,153 | 383,244 |
| [Buying intent](https://specstream.ai/data/buying-intent) | High intent B2B accounts cross joined from SEC Form D funding, active job hiring, production AI stacks, and recent vendor additions. | 517 | 4,660 | 517 |
| [Carriers](https://specstream.ai/data/carriers) | US trucking and bus carriers from FMCSA: fleet, drivers, cargo, operating authority, roadside inspections, out of service rates and crashes of the last 24 months, by carrier, state, city and cargo, and the companies registered... | 100,078 | 195,015 | 183,345 |
| [Chain store locations by city](https://specstream.ai/data/chain-locations) | The chain stores, restaurants, banks, hotels and service branches of each US city, whole, by brand and by category, with address, phone and opening hours from the brand's own store locator. | 11,529 | 6,939 | 11,582 |
| [Commercial permits](https://specstream.ai/data/commercial-permits) | High dollar US commercial, industrial, and shell building permits ($250,000+ valuation) by city, state, work type and valuation, with contractor, address, and official city portal source. | 668 | 49,455 | 668 |
| [Companies Using Software](https://specstream.ai/data/companies-using) | Companies using commercial software, cloud, AI, payment, security, and developer tools, joined from 16.58M tech stacks and 6,812 trust centers with authority rank and role emails. | 4,206 | 250,000 | 4,491 |
| [Consumer complaints](https://specstream.ai/data/consumer-complaints) | Consumer financial complaints to the CFPB by company, product and state: counts by year, issues, company responses and timely response rate, from the CFPB Consumer Complaint Database. | 669 | 5,424 | 5,380 |
| [Medical device manufacturers](https://specstream.ai/data/medical-devices) | Every FDA registered medical device manufacturer, with its 510(k) clearances, PMA approvals and recalls, by device type and country. | 4,129 | 25,920 | 39,014 |
| [Dialysis facilities](https://specstream.ai/data/dialysis) | Every Medicare certified dialysis facility in the US: Five Star rating, patient outcomes and chain from the CMS Provider Data Catalog, by facility, chain and state. | 270 | 7,471 | 7,774 |
| [Drug companies](https://specstream.ai/data/drug-companies) | US drug companies and products from the FDA National Drug Code Directory: products, dosage forms, marketing categories and classes, by company, drug, class and form. | 1,480 | 137,884 | 7,649 |
| [Ecommerce Brands by Platform and Country](https://specstream.ai/data/ecommerce-brands) | Ecommerce brands across 6 storefront platforms and 99 countries, with catalog counts, verified role emails, and cross cuts by catalog tier and enterprise status. | 639 | 250,000 | 639 |
| [Ecommerce stores](https://specstream.ai/data/ecommerce-stores) | Online stores in the SpecStream web index, deepest catalogs first among the best linked stores, by country, catalog size and web platform, with each store's product count, platform, Organization schema and public contact flags. | 389 | 246,511 | 389 |
| [ENERGY STAR certified products](https://specstream.ai/data/energy-star) | Every ENERGY STAR certified product by category and brand: model numbers, efficiency ratings and certification dates from the EPA's open data portal. | 1,389 | 18,049 | 3,809 |
| [Enterprise stores](https://specstream.ai/data/enterprise-stores) | Online stores with 100+ product catalogs read from their own pages, by catalog size and country, with authority scores and role emails. | 328 | 155,704 | 328 |
| [Environmental compliance](https://specstream.ai/data/environmental-compliance) | US facilities with environmental inspections, enforcement actions, penalties and quarters in significant noncompliance, by facility, industry and state, with a link to EPA's report on every facility. | 1,300 | 58,260 | 64,413 |
| [Expiring contracts](https://specstream.ai/data/expiring-contracts) | Active US federal prime contracts expiring in 2026 to 2028, with incumbent contractor, agency, NAICS sector, contract value, and recompete window. | 53,803 | 233,284 | 53,823 |
| [FDA device clearances](https://specstream.ai/data/fda-clearances) | Every FDA 510(k) clearance, De Novo grant and PMA decision of the last 24 months by specialty panel, product code, applicant, decision type and applicant state or country. | 837 | 11,067 | 837 |
| [FDA warning letters](https://specstream.ai/data/fda-warning-letters) | Every FDA warning letter issued in the last 24 months by issuing office, subject group, FDA subject line and year, with the company and the letter. | 85 | 1,330 | 106 |
| [Crowdfunding raises](https://specstream.ai/data/crowdfunding) | Every company that raised money under Regulation Crowdfunding (Form C) since 2016, with its website, portal, terms and financials. | 466 | 9,225 | 9,858 |
| [France companies](https://specstream.ai/data/france-companies) | Active French companies on the Sirene register by industry (NAF code), department, region and town: counts, registrations per year and month, employee bands and the newest companies. | 31,818 | 156,128 | 108,855 |
| [Funded startups](https://specstream.ai/data/funded-startups) | Freshly funded operating startups from SEC EDGAR Form D filings by city, state, industry and raise size, joined with company domains, web authority, tech stack, and published role emails. | 394 | 6,066 | 394 |
| [Foundation grants](https://specstream.ai/data/funders) | Every private foundation's grants to nonprofits from IRS Form 990 PF returns, and which foundations fund each cause in each state. | 14,780 | 129,222 | 145,196 |
| [EU and UK sanctions lists](https://specstream.ai/data/global-sanctions) | Entities and vessels on the EU consolidated financial sanctions list (European Commission FSF) and the UK Sanctions List (FCDO): counts by authority, regime, country, designation year and entry type, with the newest designated... | 142 | 3,501 | 203 |
| [H1B Visa Sponsors](https://specstream.ai/data/h1b-sponsors) | US employers sponsoring H1B visas and PERM green cards by city, state, role, occupation and wage tier, with certified case counts, offered wages, top job titles, and DOL disclosure sources. | 17,025 | 182,280 | 17,025 |
| [Home health agencies](https://specstream.ai/data/home-health) | Every Medicare certified home health agency in the US: quality rating, outcome measures and owners from the CMS Provider Data Catalog, by agency, owner and state. | 403 | 12,409 | 13,568 |
| [Hospices](https://specstream.ai/data/hospice) | Every Medicare certified hospice in the US: Hospice Care Index, patient mix and owners from the CMS Provider Data Catalog, by hospice, owner and state. | 353 | 6,470 | 7,461 |
| [Hospitals](https://specstream.ai/data/hospitals) | Every US hospital Medicare lists: star rating, penalty programs and owners from the CMS Provider Data Catalog, by hospital, owner or system, and state. | 471 | 5,435 | 6,561 |
| [Food and safety inspections](https://specstream.ai/data/inspections) | Food and safety inspections of named restaurants, shops and facilities from city, county and state portals in the last 24 months, with the result and address, updated each morning. | 10 | 199,379 | 10 |
| [Institutional holders](https://specstream.ai/data/institutional-holders) | Who holds each widely held security in Form 13F for Q2 2026: top holders by value, shares held and the change since Q1 2026. |  |  | 8,542 |
| [Institutional holdings](https://specstream.ai/data/institutional-holdings) | What each institutional manager reported in Form 13F for Q2 2026: total value, top holdings, new and exited positions. | 128 | 8,717 | 9,057 |
| [Investment advisers](https://specstream.ai/data/investment-advisers) | Every SEC registered investment adviser and exempt reporting adviser from Form ADV: assets under management, clients, fees, private funds and offices, by firm, state, city and client type. | 3,069 | 24,111 | 27,470 |
| [LEI register](https://specstream.ai/data/lei) | Legal entities with a Legal Entity Identifier from the GLEIF golden copy: counts by country, region, city, legal form, issuer and status, with the newest registrations. | 8,097 | 245,730 | 4,448 |
| [Business liens and violations](https://specstream.ai/data/liens-and-violations) | Liens and tax warrants filed against named businesses, and building and code violations by property address, on state and city portals in the last 24 months, updated each morning. | 26 | 232,410 | 26 |
| [Liquor licenses](https://specstream.ai/data/liquor-licenses) | New liquor licenses and pending applications from state and city regulators in the last 24 months, with the licensee, license type and premises, updated each morning. | 7 | 76,743 | 23,371 |
| [Mines](https://specstream.ai/data/mines) | US mines and quarries from the Mine Safety and Health Administration: operators, parent companies, commodities, citations, penalties, inspections and accident reports, by state, county, commodity, operator and mine. | 600 | 12,614 | 22,068 |
| [New health care providers](https://specstream.ai/data/new-health-providers) | Every US health care provider with a new NPI in the last 12 months, from the CMS NPPES register, by state, city, specialty and specialty group, updated each week. | 35,366 | 226,342 | 35,370 |
| [Nursing homes](https://specstream.ai/data/nursing-homes) | Every US nursing home certified by Medicare or Medicaid: star rating, fines, inspection citations and owners from the CMS Provider Data Catalog, by facility, owner and state. | 966 | 14,686 | 17,009 |
| [Workplace safety](https://specstream.ai/data/workplace-safety) | OSHA inspections, citations and penalties of the last five years, by employer, industry, state and standard, with a link to OSHA's record on every row. | 11,441 | 177,584 | 334,508 |
| [OSHA Workplace Violations](https://specstream.ai/data/osha-violations) | OSHA workplace safety inspections, serious/willful/repeat citations, penalties, and cited standards across US establishments. | 5,917 | 177,584 | 5,917 |
| [Active podcasts](https://specstream.ai/data/podcasts) | Every podcast with an episode in the last 90 days, by category and language, with how often it publishes and when it last did. | 4,586 | 250,000 | 356,572 |
| [Public companies](https://specstream.ai/data/public-companies) | Revenue, net income and total assets of companies that file annual reports with the SEC, ranked and counted by state, city and industry. | 346 | 6,761 | 6,675 |
| [Product recalls](https://specstream.ai/data/recalls) | Every CPSC, FDA food and NHTSA recall since 2015 by firm, category and store, with the hazard, units and remedy. | 999 | 21,989 | 11,491 |
| [NIH and NSF research awards](https://specstream.ai/data/research-funding) | Every NIH and NSF award of the last five fiscal years by organization, topic and state, with the open federal funding opportunities. | 4,288 | 176,803 | 16,310 |
| [SEC Registered Investment Advisers by AUM](https://specstream.ai/data/ria-by-aum) | SEC Registered Investment Advisers ranked by Regulatory AUM, joined with private fund strategies, web authority, and verified role emails. | 1,227 | 18,156 | 1,227 |
| [SaaS companies](https://specstream.ai/data/saas-companies) | SaaS and AI companies by AI stack, cloud, vendor, country and stack size, with published role emails. | 746 | 6,692 | 746 |
| [OFAC sanctions lists](https://specstream.ai/data/sanctions) | Entries on the U.S. Treasury OFAC SDN and Consolidated sanctions lists: counts by program, program in each country, program tag, country, listing year and entry type, with the newest listed entities and vessels. | 536 | 11,671 | 604 |
| [Store locations](https://specstream.ai/data/store-locations) | Every US location of a chain brand with its address, phone and opening hours, from the brand's own store locator, by brand, state and category. | 29,714 | 194,294 | 34,908 |
| [Subprocessors](https://specstream.ai/data/subprocessors) |  | 12,017 | 75,163 | 19,868 |
| [Tech churn](https://specstream.ai/data/tech-churn) | Verified SaaS vendor and subprocessor additions and removals tracked from live company trust centers, joined with web authority and role emails. | 96 | 4,715 | 96 |
| [Tech stack](https://specstream.ai/data/tech-stack) |  | 5,328 | 9,972 | 5,610 |
| [Open tenders](https://specstream.ai/data/tenders) | Open public tenders in the EU, the EEA and the UK: buyer, value, deadline and sector, from TED, Find a Tender and Contracts Finder, by country, sector and authority. | 1,853 | 28,799 | 7,986 |
| [New clinical trials](https://specstream.ai/data/clinical-trials) | Every clinical study first posted on ClinicalTrials.gov in the last 24 months by condition, sponsor class, phase and country; every trial of each company sponsor; recruiting trials by condition and phase, state and country. | 14,253 | 96,754 | 8,599 |
| [UK companies](https://specstream.ai/data/uk-companies) | Every live UK company on the Companies House register by industry (5 digit SIC code), region, county and town: counts, incorporations per year, newest companies, and companies with overdue accounts. | 20,605 | 240,553 | 110,621 |
| [H1B and PERM filings by employer](https://specstream.ai/data/hiring) | Every employer's certified H1B and PERM cases by role, place and wage, from the US Department of Labor. | 36,094 | 182,280 | 223,756 |
| [Layoff notices (WARN)](https://specstream.ai/data/layoffs) | Every WARN Act layoff and closure notice that US state labor agencies publish, by employer, state and month, each linked to the state's own page. | 1,207 | 52,709 | 43,636 |

Columns of every family's lists are in [`catalog.csv`](catalog.csv) (`columns`, separated by semicolons).

## Download, prices and the Monthly Pro Pass

- Each list is sold on its own page as CSV or Excel, paid by card with no account. A list's newest 100 rows cost $15, and the page shows the price of the whole list. Every row carries the URL it was read from.
- The [Monthly Pro Pass](https://specstream.ai/pricing) starts at $49 a month and includes 5,000 ready list rows a month plus $49 of API credit.
- A new account gets $2 of credit with no card. Search API calls are $1 per 1,000 on the fast tier and $5 per 1,000 on the default tier; the Extract API is $0.80 per 1,000 pages.
- [80,000 fast searches for $49](https://specstream.ai/deals#packs), paid once and never expiring.
- Weekly change feeds for many families: [Subprocessor Monitor](https://specstream.ai/subprocessor-monitor), [Public Tenders Monitor](https://specstream.ai/tenders-monitor), [Form D feed](https://specstream.ai/sec-form-d-feed), [FDA Monitor](https://specstream.ai/fda-monitor), [Sanctions Monitor](https://specstream.ai/sanctions-monitor), [Permits Monitor](https://specstream.ai/permits-monitor).

## Use it from an AI assistant over MCP

SpecStream's MCP server is `https://api.specstream.ai/mcp` (Streamable HTTP). Its `find_ready_list` tool searches the same catalog in plain words and returns up to five lists with row counts, prices and buy links, at no cost. To list only that tool, connect to `https://api.specstream.ai/mcp?tools=lists`.

```bash
claude mcp add --transport http specstream "https://api.specstream.ai/mcp?tools=lists"
```

Setup for Claude, ChatGPT, Cursor and VS Code: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp).

## Related open data

- [Open B2B Datasets](https://github.com/Specstreamai/open-b2b-datasets): sample CSVs of 16 lists.
- [SaaS AI subprocessor study 2026](https://github.com/Specstreamai/saas-ai-subprocessor-study-2026): which AI vendors 6,692 SaaS trust centers name.
- [Open Web Authority](https://github.com/Specstreamai/open-web-authority): the 100,000 most linked commercial domains.
- [Search API token tax benchmark](https://github.com/Specstreamai/search-api-token-tax-benchmark).

## Licence

The code and this catalog are MIT. Each dataset family states its source and its terms on its own page.

## Related data and plans

* Open samples with DOIs: [UK new companies 2026](https://zenodo.org/records/24810777), [industrial manufacturers in 45 countries](https://zenodo.org/records/24808956) and [chain store locations across 11 countries](https://zenodo.org/records/24814024)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)
