# International People Search and Public Records Guide

Use this guide to find published profiles, contact details and records, and verify whether they refer to the same person. For checks on your own accounts, breached data and removals, use [Personal Digital Footprint and Exposure Audit](https://chatgpt.com/library?file_id=libfile_b5570a122a08819197e913c9f3677c97&account_id=personal).

## Contents

1. [Choose a starting point](#1-choose-a-starting-point)
2. [Names, search engines and indexed documents](#2-names-search-engines-and-indexed-documents)
3. [Usernames, platforms and public contact details](#3-usernames-platforms-and-public-contact-details)
4. [Photos, video and file metadata](#4-photos-video-and-file-metadata)
5. [Archived pages, domains and code](#5-archived-pages-domains-and-code)
6. [Phone directories and public listings](#6-phone-directories-and-public-listings)
7. [Business and nonprofit records](#7-business-and-nonprofit-records)
8. [Courts, professional registers and property records](#8-courts-professional-registers-and-property-records)
9. [Publications, news and family history](#9-publications-news-and-family-history)
10. [Verify, record and revisit findings](#10-verify-record-and-revisit-findings)

## 1. Choose a starting point

| You have | First pass | Second pass |
|---|---|---|
| A name and city | Quoted name, city and spelling variants in two search indexes | Local-language sources, local news, relevant official registers |
| A name and employer or school | Organization website, LinkedIn, exact name plus organization | Public staff page, conference program, thesis repository, older archived page |
| An old handle | Exact handle in search engines and WhatsMyName | Native platform search, Sherlock or Maigret, archived profile URL |
| A published work email or business number | Exact phrase search and official organization directory | Published author details, public directories and archived contact pages |
| A profile photo or video | Reverse-search the image or a few sharp frames | Compare original uploads, dates, captions and image variants |
| A company name, filing or registration number | Official registry in the jurisdiction | Source filing and date, related corporate names and another jurisdiction only if relevant |
| A dead URL | Wayback Machine | Common Crawl or a national web archive |

**Access labels.** Free means the entry-level lookup is free. Account means a login or verification can be required. Paid means substantive results, documents, monitoring or exports can require payment. Regional means coverage or access depends on the jurisdiction. Live pages and published documentation were used to select tools. Individual queries and paid results depend on the identifier and plan.

## 2. Names, search engines and indexed documents

| Tool | When to use it |
|---|---|
| [Google Advanced Search](https://www.google.com/advanced_search) | Broad search with exact phrases, domain, language, region and file-type filters. |
| [Bing](https://www.bing.com/) | A second index for public web pages, news and images. |
| [Brave Search](https://search.brave.com/) | An additional independent web index for pages missed elsewhere. [Index documentation](https://search.brave.com/help/brave-search-index-right-to-be-forgotten) |
| [Yandex](https://yandex.com/) | An additional index worth testing for Cyrillic names and local-language pages. |
| [Google Alerts](https://www.google.com/alerts) | Ongoing notices for new indexed mentions of a distinctive name, public handle, or organization. |

### Copyable searches

~~~text
"First Last" "City"
"First Middle Last" "Organization"
"Last, First" "Organization"
"First Last" filetype:pdf
"First Last" filetype:pdf "Conference"
site:university.example "First Last"
site:organization.example "First Last"
site:linkedin.com/in "First Last" "Industry"
site:github.com "old-handle"
"old-handle" -site:unrelated.example
"public-address@example.com"
"First Last" "job title"
~~~

- Run variants separately. Try accent marks, an unaccented spelling, a former surname, initials, hyphens, reversed name order and the original script. Pair common names with a known organization or city.
- Search document types selectively. PDFs can include conference programs, newsletters, committee minutes, school event programs, public CVs, and filing exhibits.
- Open the original result. A snippet can reflect an older version or omit the context that distinguishes two people. For scanned documents, try the publisher's own search and nearby dates because text recognition can miss a name.

Operator reference. [Google Search Help](https://support.google.com/websearch/answer/2466433?hl=en)

## 3. Usernames, platforms and public contact details

### Username and public profile tools

| Tool | Input and result | Access and limits |
|---|---|---|
| [WhatsMyName web app](https://whatsmyname.app/) | Public handle to potential profiles. | Browser tool using the community-maintained [WhatsMyName dataset](https://github.com/WebBreacher/WhatsMyName). |
| [Namechk](https://namechk.com/) | Handle to availability or possible presence. | Browser tool. Availability checks can flag reserved names. |
| [Sherlock](https://github.com/sherlock-project/sherlock) | Handle to candidate profile URLs across supported sites. | Open-source command-line tool. Useful for repeatable checks. |
| [Maigret](https://github.com/soxoj/maigret) | Handle to candidate profiles and reports. | Open-source tool. Useful when you want structured output and wider site coverage. |
| [Gravatar API](https://docs.gravatar.com/rest/api-data-specifications/endpoints-references/) | SHA-256 hash of an email or a profile slug to a published Gravatar profile. | Technical option. Check the source profile and its actual public fields. |
| [Social Searcher](https://www.social-searcher.com/) | Terms and names to indexed social mentions. | Cross-platform starting point. Use native searches to fill gaps. |

### Find a published contact address

- **From a name to a public work email.** Start with the official staff directory or professional profile. Search the exact name on the organization’s domain and check contact pages, paper author details and conference programs. Record the published address and date. A guessed company email pattern provides a hypothesis.
- **From a known email to public mentions.** Search the exact address in quotes. Check public portfolios, author pages and archived contact pages for the context and date.

### Native searches worth checking

| Platform | What may be visible |
|---|---|
| [LinkedIn](https://www.linkedin.com/) | Public profile fields, work history, education, featured links, posts and organization pages. [Public visibility settings](https://www.linkedin.com/help/linkedin/answer/a16659373) |
| [Reddit](https://www.reddit.com/search/) | Public posts, comments and handles. Search within a subreddit when a topic or project is known. [Search reference](https://support.reddithelp.com/hc/en-us/articles/19696541895316-Available-search-features) |
| [GitHub](https://github.com/search), [GitLab](https://gitlab.com/explore) and [Stack Overflow](https://stackoverflow.com/users) | Public repos, issues, discussions, answers and profile links. Review old project pages when checking your own footprint. [GitHub search guide](https://docs.github.com/en/search-github/searching-on-github) |
| [Facebook](https://www.facebook.com/), [Instagram](https://www.instagram.com/), [TikTok](https://www.tiktok.com/), [X](https://x.com/search), [Bluesky](https://bsky.app/) and [YouTube](https://www.youtube.com/) | Public bios, posts, channels and linked accounts. Search exact handles and display names. Results depend on login state and visibility. |
| [Google Maps](https://maps.google.com/) | Public reviews, ratings, photos and contributions visible from a profile. [Visibility help](https://support.google.com/maps/answer/9514690?hl=en) |
| [Internet Archive](https://archive.org/) | Public uploads, collections and indexed material. Use Wayback separately when you have a page URL. |

A handle match is a lead. A verified cross-link between two accounts, a unique shared project, or a consistent public work history is stronger evidence than a similar avatar or display name.

## 4. Photos, video and file metadata

| Tool | Best use |
|---|---|
| [Google Lens](https://images.google.com/) | Find visually similar images and pages using the same picture. Try both the full image and a crop that excludes interface elements. [Help](https://support.google.com/websearch/answer/1325808?hl=en) |
| [TinEye](https://tineye.com/) | Find exact and modified copies of an image, including cropped and resized versions. [Matching FAQ](https://tineye.com/faq) |
| [Bing Visual Search](https://www.bing.com/visualsearch) | Check another image index for duplicates and visually similar content. [Microsoft help](https://support.microsoft.com/en-us/bing/using-bing-visual-search) |
| [Yandex Images](https://www.yandex.com/images) | Cross-check a different image index, including results outside English-language pages. |
| [Lenso.ai](https://lenso.ai/en) | Duplicates and similar images. Face search is available in selected regions. [Regional note](https://api.lenso.ai/en/blog/guides/find-people-by-image-with-lensoai-face-search) |
| [InVID-WeVerify](https://www.invid-project.eu/tools-and-services/invid-verification-plugin/) | Extract video keyframes and reverse-search them across image engines. |
| [ExifTool](https://github.com/exiftool/exiftool) | Inspect metadata in a file you lawfully have. Useful fields include author, creator, timestamps and GPS when present. Process locally when auditing personal photos and documents. |
| [Search by Image](https://bellingcat.gitbook.io/toolkit/more/all-tools/search-by-image) | Browser extension that makes it easier to compare multiple reverse-image engines. |

**Verification.** Compare the earliest dated page you can verify, the caption, surrounding text, publisher and image variants. An engine’s first-seen date describes its own index. File metadata can be stripped, edited or inherited from a template.

## 5. Archived pages, domains and code

| Tool | What it can establish |
|---|---|
| [Wayback Machine](https://web.archive.org/) | Whether a specific page was captured and what a dated snapshot displayed. Try the old domain, HTTP and HTTPS variants, and the exact profile path. [Archive help](https://help.archive.org/help/using-the-wayback-machine/) |
| [Common Crawl Index](https://index.commoncrawl.org/) | Whether a URL appears in a public crawl index. Technical results may point to a WARC record. |
| [Library of Congress Web Archives](https://www.loc.gov/programs/web-archiving/) | Curated web captures, especially material collected for US events, institutions and themes. Some access depends on collection permissions. |
| [UK Web Archive](https://www.webarchive.org.uk/) | Archived UK websites. Public online viewing and on-site access can differ by collection. |
| [Australian web archives](https://www.library.gov.au/discover/what-we-collect/archived-websites) | Archived Australian web content and guidance on finding the right collection. |
| [ICANN Registration Data Lookup](https://lookup.icann.org/en) | Current domain registration data where published, including registrar and status. Personal registrant fields are often redacted. |
| [PublicWWW](https://publicwww.com/) | Search indexed HTML or JavaScript for a known public snippet when comparing sites. A shared analytics or template identifier is a lead that needs corroboration. |
| [GitHub Code Search](https://github.com/search?type=code) | Search public code for a project name or an email already published by its owner. Inspect old public commits for author metadata and source dates. [Commit email documentation](https://docs.github.com/en/account-and-profile/concepts/email-addresses) |

Capture the page’s own date and the archive capture date separately. An archived biography may accurately describe an earlier period and still be outdated today.

## 6. Phone directories and public listings

A number can appear in a subscriber directory, caller ID database, broker profile, business listing or public webpage. Check the relevant source separately. Subscriber names, crowdsourced labels and registered account signals carry different weight.

### International and regional phone searches

| Region | Sources | Best for |
|---|---|---|
| Multiple countries | [Truecaller](https://www.truecaller.com/reverse-phone-number-lookup), [Sync.ME](https://sync.me/) and [tellows](https://www.tellows.com/) | Reverse number lookup and caller labels. Tellows is particularly useful for user-reported calls. Results vary by country, listing and login state. |
| United States | [Whitepages](https://www.whitepages.com/), [FastPeopleSearch](https://www.fastpeoplesearch.com/) and [Spokeo](https://www.spokeo.com/) | Broker and public-record aggregation. Some details are paid. [FTC guide](https://consumer.ftc.gov/articles/what-know-about-people-search-sites-sell-your-information) |
| Canada | [Canada411](https://www.canada411.ca/) | Published Canadian contact listings and reverse phone lookup. |
| United Kingdom | [192.com People](https://www.192.com/people/) | UK people-search records from several sources. Some results require credits. |
| France | [PagesBlanches](https://www.pagesjaunes.fr/pagesblanches) | Listed individuals and contact details. |
| Germany | [Das Örtliche](https://www.dasoertliche.de/) | Listed people and organizations. |
| Austria | [Herold Telefonbuch](https://www.herold.at/telefonbuch/) | Listed private individuals and business contacts. |
| Switzerland | [local.ch](https://www.local.ch/en/tel) and [search.ch](https://search.ch/tel/index.en.php) | Listed Swiss numbers, names and addresses. |
| Netherlands | [Telefoonboek](https://www.telefoonboek.nl/) | Dutch directory listings. |
| Italy | [PagineBianche](https://www.paginebianche.it/) | Italian directory listings. [Publisher page](https://www.italiaonline.it/corporate/iol/brand/paginebianche/) |
| Sweden | [Hitta](https://www.hitta.se/) and [Eniro](https://www.eniro.se/) | Swedish people and business listings. |
| Norway | [1881](https://www.1881.no/) | Norwegian people and business listings. [Publisher overview](https://om.1881.no/om-oss/1881no--yellow-pages-norway-and-white-pages-norway) |
| Denmark | [Krak](https://www.krak.dk/) | Danish people and business listings. |
| Australia | [White Pages Australia](https://www.whitepages.com.au/) | Listed people, government and organizations. |
| New Zealand | [White Pages New Zealand](https://whitepages.co.nz/) | Listed people and organizations. [Search help](https://whitepages.co.nz/pages/website-help/) |

### Find and remove your own broker listings

| Tool | Access and scope |
|---|---|
| [DuckDuckGo broker opt-out guides](https://duckduckgo.com/duckduckgo-help-pages/resources/opt-out-guides) | Free catalog of broker descriptions and removal instructions. Especially useful for US people-search sites. |
| [Optery](https://www.optery.com/pricing/) | Exposure reporting and paid removal plans. Personal coverage includes the US, Canada excluding Quebec, Australia, New Zealand and South Africa. [Country availability](https://help.optery.com/en/article/does-optery-work-in-other-countries-than-the-united-states-eg-canada-uk-australia-netherlands-1fr62gn/) |
| [Incogni Exposure Scanner](https://incogni.com/am-i-exposed) | Initial scanner with a separate paid removal product. Verify the scanner’s scope and the subscription’s country coverage separately. [Supported countries](https://support.incogni.com/hc/en-us/articles/5285682832402-In-which-countries-is-Incogni-available) |
| [DeleteMe international plans](https://help.joindeleteme.com/hc/en-us/articles/26605119690899-Does-Deleteme-have-International-Plans-outside-of-the-US) | Paid broker removal with country-specific plans and coverage. |
| [Truecaller unlisting](https://www.truecaller.com/unlisting) | Official unlisting form for your own number. Separately check the source directory if the number also appears there. |

A broker result can merge people with similar names or keep an old address. Confirm the listing belongs to you before requesting removal, save the direct URL, and revisit the source after the request.

## 7. Business and nonprofit records

Start with a person’s public organization name, registration number, jurisdiction or professional role. A company filing usually establishes a filed relationship on a date. A company’s registered office can be an accountant’s, agent’s or service address.

| Coverage | Source | Search notes |
|---|---|---|
| International | [OpenCorporates](https://opencorporates.com/) | Search company names and compare jurisdictions. Officer data depends on the source registry. [Officer search documentation](https://knowledge.opencorporates.com/knowledge-base/searching-for-an-officer/) |
| EU, Iceland, Liechtenstein and Norway | [EU Find a Company / BRIS](https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-search-company-eu/general-information-find-company_en) | Cross-border access to participating business registers. Information and document access depend on the underlying registry. |
| United Kingdom | [Companies House](https://find-and-update.company-information.service.gov.uk/) | Companies, officers and filings. Compare appointment and resignation dates. |
| United States | [SEC EDGAR](https://www.sec.gov/edgar/search/) and the relevant Secretary of State | EDGAR covers SEC filings, including some named executives and owners. Use the state registry for ordinary entity registrations. |
| Canada | [Corporations Canada](https://ised-isde.canada.ca/cc/lgcy/fdrlCrpSrch.html?lang=eng) | Federal corporations. Also check the provincial register when the entity was formed provincially. |
| Switzerland | [Zefix](https://www.zefix.ch/), [SHAB](https://www.shab.ch/) and [Moneyhouse](https://www.moneyhouse.ch/en) | Official company search and notices, plus a commercial index. [Federal Office of Justice overview](https://www.bj.admin.ch/de/handelsregister-zefix-und-regix) |
| Albania | [QKB Business Register](https://qkb.gov.al/en/business-register/) | National business registry. Use the entity’s local spelling or identifier where available. |
| Finland | [YTJ](https://ytj.fi/en/index/companysearch.html) | Basic company and association details. The service explains limits on some sole trader data. |
| Australia | [ASIC company and organisation registers](https://www.asic.gov.au/online-services/search-asic-registers/company-and-organisation-registers) | Find companies and registered names. Some extracts require a fee. |
| New Zealand | [Companies Register](https://companies-register.companiesoffice.govt.nz/) | Search companies and inspect registered filings and relationships where available. |
| Singapore | [ACRA Bizfile](https://www.acra.gov.sg/resources/eservice-tools-portals/bizfile/) | Entity search. Business profiles and additional documents can be paid. |
| Hong Kong | [Companies Registry e-Search](https://www.cr.gov.hk/en/electronic/e-servicesportal/e-search.htm) | Registered companies and records available through official electronic services. |
| India | [MCA Corporate Data Management](https://www.mcacdm.nic.in/company-master-details) | Company and LLP master data. Start with the legal name or company identifier. |
| Japan | [National Tax Agency Corporate Number Search](https://www.houjin-bangou.nta.go.jp/en/) | Corporate number, entity name and registered location. English search is useful for entities with English details registered. |
| United Arab Emirates | [Official business-licence lookup directory](https://u.ae/en/information-and-services/business/important-digital-services/inquire-about-licences-names-and-activities) | Federal and emirate-level licence services. |
| Saudi Arabia | [Commercial Registration Data](https://my.gov.sa/en/services/18443) | Search an establishment by name or unified national number. |
| South Africa | [CIPC](https://www.cipc.co.za/) | Start from the authority’s current registry search link. Some routes require sign-in. |
| Brazil | [Consultar CNPJ](https://www.gov.br/pt-br/servicos/consultar-cadastro-nacional-de-pessoas-juridicas) | Official registration details and available company relationships. |
| Mexico | [Registro Público de Comercio](https://www.gob.mx/tuempresa/es/articulos/registro-publico-de-comercio-rpc?idiom=es) | Official commercial registry access and information about available filings. |
| Chile | [Registro de Empresas y Sociedades](https://www.registrodeempresasysociedades.cl/BuscarActuaciones2.aspx) | Search filings by company name, RUT or date. |
| International directory | [Companies House overseas registries list](https://www.gov.uk/government/publications/overseas-registries/overseas-registries) | Starting point for other countries. Confirm any moved registry from the government’s current portal. |

For US nonprofit filings, use [IRS Tax Exempt Organization Search](https://www.irs.gov/charities-non-profits/tax-exempt-organization-search) and open the organization’s available filings. For England and Wales, use the [Charity Commission register](https://www.gov.uk/find-charity-information). Search by organization first, then compare trustee or officer names and dates inside the record.

## 8. Courts, professional registers and property records

### Criminal cases, charges, convictions and appeals

**Start with the jurisdiction and case number when available.** A police announcement, charge, court docket entry, conviction, sentence and appeal are different events. Look for the final disposition and later appeal entries. Public collections can omit local, sealed, expunged, anonymized or unpublished cases. Record the source’s exact language and date.

| Jurisdiction | Public lookup | What the source covers |
|---|---|---|
| United States, federal | [PACER](https://pacer.uscourts.gov/) and [US Courts case search guide](https://www.uscourts.gov/court-records/find-a-case-pacer) | Federal dockets and available filings. An account is required and fees may apply. Use the case locator if the district is unknown. |
| United States, free starting point | [CourtListener](https://courtlistener.com/) | Published opinions and some federal dockets and filings through RECAP. Confirm important entries against the issuing court. |
| United States, state and local | Official state judiciary, county court or court clerk | Search the state judiciary for its public case portal. Check the relevant county and court level. Federal and state court systems are separate. |
| United States, custody | [Federal Bureau of Prisons Inmate Locator](https://www.bop.gov/inmateloc/) | Federal custody information. Use the docket or judgment to verify the offence and disposition. |
| United States, public registry | [NSOPW](https://www.nsopw.gov/) | Links participating public state, territorial and tribal sex offender registries. Confirm the result at the contributing jurisdiction. [Scope](https://www.nsopw.gov/faqs) |
| United States, prosecution announcements | [US Department of Justice news](https://www.justice.gov/news) | Announcements about charges, pleas, sentencing and enforcement. Check each release’s stage and the underlying case. |
| England and Wales | [Find Case Law](https://caselaw.nationalarchives.gov.uk/) and [Crown Prosecution Service News](https://www.cps.gov.uk/news) | Published judgments and prosecution announcements. Add the court and date to narrow your search. [Criminal case stages](https://www.cps.gov.uk/about-cps/how-a-criminal-case-works) |
| UK and Ireland | [BAILII](https://www.bailii.org/) | Published decisions and legal materials across the covered jurisdictions. |
| Canada | [CanLII](https://www.canlii.org/) | Published court and tribunal decisions. For a case file or docket, look up access at the provincial court or registry. |
| Australia | [AustLII](https://www.austlii.edu.au/) | Published decisions across participating courts. Consult the relevant court for its separate access process. |
| EU courts and insolvency | [CURIA](https://curia.europa.eu/) and [interconnected insolvency registers](https://webgate.ec.europa.eu/iri/index.html) | EU court decisions and participating national insolvency records, respectively. Insolvency records concern financial proceedings. |
| India | [eCourts Services](https://ecommitteesci.gov.in/service/ecourts-services-portal/) | Case status, daily orders and judgments where published. Use the official court or CNR identifier when possible. |
| Kenya and Southern Africa | [Kenya Law](https://kenyalaw.org/) and [SAFLII](https://www3.saflii.org/) | Published case law. Kenya Law also provides court cause lists. |
| United States, wanted notices | [FBI Most Wanted](https://www.fbi.gov/wanted) | Public bulletins. Read the exact notice and check its status and the underlying case. |
| International wanted notices | [INTERPOL public Red Notices](https://www.interpol.int/How-we-work/Notices/Red-Notices/View-Red-Notices) | A published subset of notices seeking location and provisional arrest. A notice may concern prosecution or a sentence. Verify the issuer and current status. [How Red Notices work](https://www.interpol.int/en/How-we-work/Notices/Red-Notices) |

**Example.** A 2023 release says an individual was charged. A 2024 court docket shows dismissal on one count and conviction on another. A 2025 appellate judgment reverses the conviction and orders a retrial. A search result showing the 2023 release establishes only what the prosecutor announced then. Record each event separately and look for the later docket before summarizing the status.

For area-level crime patterns, use [FBI Crime Data Explorer](https://cde.ucr.cjis.gov/) in the US or [Police.uk local crime information](https://www.police.uk/pu/your-area/) in England and Wales. These sources describe reported incidents or statistics for a place and time. Use court and public agency sources for a named case.

### Official criminal-record certificates

For your own criminal-record certificate or an authorized vetting route, see the country-by-country table in **Personal Digital Footprint and Exposure Audit**. The public sources above cover available case records and notices.

### Other official and specialty records

| Topic | Sources and interpretation |
|---|---|
| Sanctions | [US OFAC](https://sanctionssearch.ofac.treas.gov/), [UK Sanctions List](https://www.gov.uk/government/publications/the-uk-sanctions-list), [EU Sanctions Tracker](https://data.europa.eu/apps/eusanctionstracker/about/), [Australia DFAT](https://www.dfat.gov.au/international-relations/security/sanctions/consolidated-list) and [OpenSanctions](https://www.opensanctions.org/). Match the issuing authority, identifiers and status. |
| Offshore company records | [ICIJ Offshore Leaks Database](https://offshoreleaks.icij.org/). A matching entry shows a documented relationship in the underlying source. Legitimate offshore arrangements exist. |
| Finance registration | [FINRA BrokerCheck](https://brokercheck.finra.org/) and [UK FCA Register](https://register.fca.org.uk/s/). Compare registration, employer, dates and disclosures. |
| Medical registration | [UK GMC](https://www.gmc-uk.org/registration-and-licensing/our-registers), [UK Nursing and Midwifery Council](https://www.nmc.org.uk/registration/search-the-register/), [Australia Ahpra](https://www.ahpra.gov.au/Registration/Registers-of-Practitioners.aspx) and [US NPI Registry](https://npiregistry.cms.hhs.gov/). A US NPI identifies a provider. Verify an active licence with the appropriate licensing board. |
| Property records | [England and Wales Land Registry](https://www.gov.uk/search-property-information-land-registry), [NYC ACRIS](https://www.nyc.gov/site/finance/property/acris.page), [Ontario OnLand guidance](https://www.ontario.ca/page/overview-land-registry) and [New Zealand LINZ Land Record Search](https://www.linz.govt.nz/products-services/landonline/landonline-products/land-record-search). Coverage and fees are local. A record of ownership and a person’s current residence are separate facts. |

## 9. Publications, news and family history

### Publications, authors and inventors

| Tool | Best use |
|---|---|
| [ORCID](https://orcid.org/orcid-search/search) | Look for a public researcher identifier, affiliations, publication links and name variants. |
| [OpenAlex](https://openalex.org/) | Find authors, institutions and research outputs. Check the underlying publication because automatic author grouping can be wrong. |
| [Google Scholar](https://scholar.google.com/) | Broad scholarly search, including some papers, theses and institutional repositories. |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Biomedical publications. Pair the author name with an institution or research area. |
| [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | Technical source for publisher-supplied DOI metadata. Use to verify a citation or publication date. |
| [Google Patents](https://patents.google.com/) and [WIPO PATENTSCOPE](https://www.wipo.int/en/web/patentscope) | Search published patent records by inventor, applicant or keyword. Compare the inventor and applicant fields separately. |
| University repositories and conference sites | Search a known institution for a name plus terms such as thesis, speaker, faculty or award, using local equivalents where relevant. Follow the published program or repository record. |

### Newspaper, local history and genealogy collections

| Region | Sources |
|---|---|
| United States | [Chronicling America](https://guides.loc.gov/chronicling-america/) and local newspaper archives. Chronicling America covers historical newspapers. |
| UK and Wales | [UK National Archives newspaper guide](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/newspapers) and [Welsh Newspapers Online](https://newspapers.library.wales/). |
| Europe | [Europeana Newspapers](https://www.europeana.eu/en/europeana-newspapers-help-guides) and national library collections linked from it. |
| Australia | [National Library of Australia newspaper research guide](https://www.library.gov.au/research/research-guides-0/overseas-newspapers-research-guide), which includes overseas collections. Use the national library’s [Trove](https://trove.nla.gov.au/) for Australian material. |
| New Zealand and Pacific | [Papers Past](https://paperspast.natlib.govt.nz/) for historical newspapers, periodicals and other material. |
| Brazil | [Hemeroteca Digital Brasileira](https://bndigital.bn.gov.br/hemeroteca-digital/) for historical Brazilian periodicals. |
| Israel | [National Library newspaper archive](https://www.nli.org.il/en/newspapers) for digitized collections. |
| Multiple countries | [FamilySearch Historical Records](https://www.familysearch.org/en/search/) for genealogical records. Search by place and period. Visibility depends on the collection, and user-contributed family trees need independent confirmation. |

For recent news, search local publishers and official press pages for the name plus the relevant event, organization or court. Check corrections and follow-ups. Use the reporting date and event date separately.

## 10. Verify, record and revisit findings

### Confidence rubric

| Label | Evidence | Example |
|---|---|---|
| Confirmed | The original source explicitly links the person or their own verified identifier to the record. Dates and context fit. | A person’s public portfolio links to their GitHub profile, and the repository identifies the same project. |
| Likely | Two independent sources align on several details, but the original link or primary record is missing. | A conference program and employer announcement match the name, specialty and date. |
| Possible | One matching field or a machine-generated result. | A username appears on another site or a caller ID label matches a name. |
| Conflicting | Reliable sources disagree on dates, affiliations, identity or case status. | An early charge announcement is still indexed but a newer docket records dismissal. Retain both dates and use the court to establish the outcome. |

### Copyable evidence log

~~~markdown
| Observed date | Claim or field | URL and source type | Record date | Matching details | Status and next check |
|---|---|---|---|---|---|
| YYYY-MM-DD | Public profile links to project | Official profile URL | YYYY-MM-DD | Handle and project | Confirmed |
| YYYY-MM-DD | Same name in a court record | Court and case number | YYYY-MM-DD | Name only | Possible. Verify jurisdiction and disposition. |
~~~

### Worked examples

**Common name.** Search the exact name with a city and employer. Open the organization’s staff page or a dated filing. Compare the person’s role and time period with a separate original source. Keep unrelated results separate, even when they rank higher.

**Criminal allegation.** Use the article or release to identify the court, jurisdiction and case number. Find the docket or judgment. Record the exact charges and outcome as published, and check for a later appeal. If you can verify only an allegation, keep the entry at that stage.

### Further directories

- [Bellingcat Online Investigations Toolkit](https://bellingcat.gitbook.io/toolkit) for additional techniques and country-specific tools.
- [Companies House overseas registries](https://www.gov.uk/government/publications/overseas-registries/overseas-registries) for company registers beyond the examples above.
- [National Library of Australia overseas newspapers guide](https://www.library.gov.au/research/research-guides-0/overseas-newspapers-research-guide) for national press collections.

---

<div align="center">

**Author / Gresa Hisa**

</div>
