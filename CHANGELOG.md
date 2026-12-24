# Changelog

## Unreleased

Regenerated from the updated API contract. No change to the method signatures.

**Persons: ages instead of birth dates**

- `date_of_birth` and `birth_month` stay in the types and are always empty.
  Persons carry `birth_year` and `age` (current calendar year minus birth
  year); French officers carry `birth_year` only.
- Persons under 18 are not named. Where owners are listed, their row stays
  without a name and with the new `hidden_reason` set to `"minor"`; everywhere
  else they are left out.

## 1.12.0 (2026-12-23)

Regenerated from the updated API contract. Additive.

**Finland**

- Finnish companies (`FI`, register type `FI-YTJ`) are now available through
  the API: search, autocomplete, company profiles and the feeds accept and
  return them. `Country`, `country_code` and `RegisterType` carry `FI` and
  `FI-YTJ`, and `rechtsform` adds 27 Finnish legal forms (for example
  `"Osakeyhtiö"`, `"Julkinen osakeyhtiö"`, `"Osuuskunta"`).
- Company profiles include `fi_register`, present for Finnish companies only:
  Business ID (Y-tunnus) and the date it was granted, Trade Register status
  with the registration and end dates, liquidations, bankruptcies and
  reorganisations with their dates (`FiSituation`), register entries such as
  the VAT register (`FiRegisterMembership`), current parallel and auxiliary
  names (`FiOtherName`), taxable income and taxes assessed per tax year
  (`FiTaxYear`) and the date of the register data. It names no natural
  persons.
- Financial figures are available for Finnish companies that filed their
  annual accounts in digital form. There are no copies of the filed documents.
- `region` accepts the 19 Finnish regions (`"FI-18"` Uusimaa, `"FI-11"`
  Pirkanmaa, `"FI-19"` Varsinais-Suomi, …).
- `InsolvencyCategory` adds the Finnish bankruptcy and restructuring notices
  (`"Konkurssi alkanut"`, `"Konkurssi päättynyt"`,
  `"Yrityssaneeraus alkanut"`, `"Yrityssaneeraus päättynyt"`), and legal
  status events list the Finnish register (`prh`) among their `sources`.
- Finnish company IDs are `FI.` followed by the eight digits of the Business
  ID without its hyphen. Finnish companies support `details` and `history`
  subscriptions; `history` carries the legal-status timeline. `shareholders`
  and `ubo` answer `not_applicable` for Finland.

The contract has no other changes.

## 1.11.0 (2026-12-22)

Regenerated from the updated API contract. Additive for code that reads
responses; code that builds a `CompanyDetail` itself needs the new
`pl_public_body_register` field, which is `None` for other companies.

**Lithuania**

- Lithuanian companies (`LT`, register type `LT-JAR`) are now available through
  the API: search, autocomplete, company profiles and the feeds accept and
  return them. `Country`, `country_code` and `RegisterType` carry `LT` and
  `LT-JAR`, and `rechtsform` adds the Lithuanian legal forms (for example
  `"Uždaroji akcinė bendrovė"`, `"Akcinė bendrovė"`, `"Mažoji bendrija"`).
- Company profiles include `lt_register`, present for Lithuanian companies
  only: legal-entity code, registration and removal dates, legal status
  (Lithuanian and English) and its date, share capital, which management
  bodies are registered and since when, the number of participants by
  category, whether the participant and beneficial-owner lists were filed,
  NGO and support-recipient status, unfiled or late annual accounts, taxes
  paid per year (`LtTaxYear`) and the date of the register data. It names no
  natural persons.
- `region` accepts the ten Lithuanian counties (`"LT-VL"` Vilnius,
  `"LT-KU"` Kaunas, `"LT-KL"` Klaipėda, …).
- `InsolvencyCategory` adds the Lithuanian insolvency statuses
  (`"Bankrutuojantis"`, `"Bankrutavęs"`, `"Likviduojamas dėl bankroto"`,
  `"Restruktūrizuojamas"`), and legal status events list the Lithuanian
  register (`lrjar`) among their `sources`.
- Lithuanian company IDs are `LT.` followed by the nine-digit legal-entity
  code. Lithuanian companies support `details` and `history` subscriptions;
  `history` carries the legal-status timeline. `shareholders` and `ubo` answer
  `not_applicable` for Lithuania.

**Also in the contract**

- French company profiles list officers in `management`, with the birth year
  only. `Member` adds `appointed_on` and `prospecting_opt_out` for them: when
  `prospecting_opt_out` is `True`, never use that officer for direct
  marketing. `auditors` also covers France, and legal status events add
  `rne` to `sources`.
- Company profiles include `pl_public_body_register` (REGON, website and the
  date last seen in the Catalogue of Public Entities) for Polish public
  bodies, and `rechtsform` adds their eight legal forms (for example
  `"Uczelnia publiczna"`, `"Jednostka samorządowa"`).
- Autocomplete accepts a `limit` above 25 and returns up to 25 suggestions.
  The API description documents its own limit of 20 requests per second,
  counted apart from the other calls; its calls still count toward the minute
  limit.

## 1.10.0 (2026-12-16)

Regenerated from the updated API contract. Additive.

**France**

- French companies (`FR`, register type `FR-SIREN`) are now available through
  the API: search, autocomplete, company profiles and the feeds accept and
  return them. `Country`, `country_code` and `RegisterType` carry `FR` and
  `FR-SIREN`, and `rechtsform` adds the French legal forms (for example
  `"SAS, société par actions simplifiée"`, `"Société en nom collectif"`,
  `"SELARL"`).
- Company profiles include `fr_register`, present for French companies only:
  SIREN and seat SIRET, creation and registration dates, share capital, the
  commercial court registry (`greffe_code`), dissolution, dormancy and
  liquidation-closure dates, corporate purpose, declared domain names, NAF
  activity codes, employee band and enterprise category with their reference
  years, ESS and société à mission flags, `prospecting_opt_out` (the company
  objects to direct marketing), `partial_diffusion` and the date of the
  register data.
- `region` accepts the French regions and overseas territories (`"FR-IDF"`
  Île-de-France, `"FR-ARA"` Auvergne-Rhône-Alpes, `"FR-971"` Guadeloupe, …).
- `InsolvencyCategory` adds the French insolvency notice kinds (for example
  `"Ouverture de liquidation judiciaire"`, `"Adoption d'un plan"`), and legal
  status events list the French sources (`sirene`, `bodacc`) among their
  `sources`.

**Also in the contract**

- French company IDs are `FR.` followed by the nine-digit SIREN.
- French companies support `details` and `history` subscriptions; `history`
  carries the legal-status timeline. `shareholders` and `ubo` answer
  `not_applicable` for France.
- The API description documents the French data sources, their attribution
  and update cadence.

## 1.9.0 (2026-12-16)

Regenerated from the updated API contract. Additive.

**Estonia**

- Estonian companies (`EE`, register type `EE-AR`) are now available through
  the API: search, autocomplete, company profiles and the feeds accept and
  return them. `Country`, `country_code` and `RegisterType` carry `EE` and
  `EE-AR`, and `rechtsform` adds the Estonian legal forms (for example
  `"Osaühing"`, `"Aktsiaselts"`, `"Mittetulundusühing"`).
- Company profiles include `ee_register`: registry code, legal form (Estonian
  and English), status and its date, registration and deletion dates, VAT
  registration, share capital, financial-year end and the newest
  annual-report year.
- `region` accepts the Estonian counties (`"EE-37"` Harju, `"EE-79"` Tartu, …).
- `InsolvencyCategory` adds the Estonian bankruptcy notice kinds, and legal
  status events list the Estonian register (`arireg`) among their `sources`.

**Also in the contract**

- Search: `ust_id_nr` is accepted as another spelling of the `ust_idnr`
  filter, matching the field name in company responses.
- `FinancialMetric["revenue_basis"]` (`turnover`, `premiums` or
  `insurance_revenue`) says what `revenue` measures; `claims` carries an
  insurer's claims incurred.
- Feed responses also carry the `pagination` object of the other list
  endpoints.
- Error bodies document `allowed` (422 for unknown query parameters),
  `balance` and `cost` (402) and `existing_subscription_id` (409 on
  subscription create).
- Webhook payload schemas (`WebhookBody` and related) are part of the
  generated types.
- Response `TypedDict`s now mark every field the API always sends as
  required: a field without a value is sent as `None`, never left out.

## 1.8.0 (2026-12-11)

Additive, non-breaking.

- `download_financial_document(eu_id, file_id)`: presigned download URL for a
  filed annual-accounts file (German and Austrian companies), using the
  `attachment["file_id"]` of a `financial_publications` entry whose
  attachment has `downloadable` set. Billed once per file.
- `get_credit_balance()`: the account's free monthly and purchased credits.
  Free.
- Both new methods take an optional per-call `timeout`.

**Fixed**

- Live calls (`fetch_realtime=True`, document listings and downloads) are no
  longer retried after a server error that did not come from the API itself,
  such as a proxy's 502, Cloudflare's 520–524 or an HTML error page. Such a
  call may have completed and been billed; the `ServerError` now says so. A
  server error from the API itself (`application/problem+json`) is still
  retried, because the API never bills a call that failed on the server.
- A `503` with `Retry-After` is now waited out like a 429 (up to 20 seconds);
  a longer wait is raised at once.
- Ids that are empty, `.` or `..` now raise `ValueError` before anything is
  sent. Encoded or not, they would have reached a different endpoint.

**Changed**

- `retry_after` is now available on every `APIError`: set from the server's
  `Retry-After` on a 429 or a 503, otherwise `None`.
- A random 0–0.25 seconds is added to the server's `Retry-After`, still
  within the 20-second cap, so clients that were told the same wait do not
  all return at the same moment. The default stays at 2 retries.
- README: 800 free credits every month; `with FirmenData(...) as fd` and
  `close()`; the subscription methods `list_subscriptions`,
  `get_subscription`, `delete_subscription`, `list_events` and `get_event`;
  keep at most 5 requests in flight per account.
- The publish workflow only publishes from a version tag; a manual run from
  a branch is skipped.

## 1.7.0 (2026-12-10)

Regenerated from the updated API contract. Additive; one response field is
now nullable (see **Search**).

**Poland, Belgium, Latvia, Denmark and Norway**

- Polish (`PL`, register type `PL-KRS`), Belgian (`BE`, `BE-KBO`), Latvian
  (`LV`, `LV-UR`), Danish (`DK`, `DK-CVR`) and Norwegian (`NO`, `NO-ENH`)
  companies are now available through the API: search, autocomplete, company
  profiles and the feeds accept and return them. `Country`, `country_code`
  and `RegisterType` carry `BE`, `LV`, `DK`, `NO` and their register types,
  and `rechtsform` adds the Belgian, Latvian, Danish and Norwegian legal forms
  (for example `'BV / SRL (BE)'`, `'Sabiedrība ar ierobežotu atbildību'`,
  `'Anpartsselskab'`, `'Aksjeselskap'`).
- Company profiles include a register block per country: `be_register`,
  `lv_register`, `dk_register` and `no_register` (identification number,
  legal form, status and dates, activity, and the country's own register
  facts such as Belgian establishments, Latvian former names, Danish
  production units or Norwegian register memberships).
- `contact.direct_marketing_notice` is set when the register forbids using
  the company's contact data for direct marketing (Danish companies marked
  reklamebeskyttet); show it with the contact data.
- `InsolvencyCategory` adds the insolvency notice kinds of more countries,
  and legal status events list the new registers among their `sources`.

**Search**

- New filters `region` (region keys in any country: ISO 3166-2 such as
  `DE-BY` or `NO-03`, ONS region codes for the UK) and `legal_form_category`
  (`limited_company`, `stock_company`, `general_partnership`, … across
  countries), both typed on `SearchFilters`.
- `SearchHit.legal_status` is now `null` for a company appended by
  `fetch_realtime` whose status is not known yet. Code that reads it as always
  set should handle `None`.

**Financials**

- `financial_publications[].attachment` carries `downloadable` (whether the
  API's annual-accounts file download serves the file; DE and AT) and
  `content_type`. The client has no method for that download yet.

**Other**

- `vat_verification_source` adds `tax_register`: the country's own VAT
  register lists the company as an active VAT payer under the number.
- `lei_graph.ultimate_parent`: the ultimate parent in the LEI graph, when reported
  and not the direct parent.
- `get_list`: `sort_direction` defaults to `asc` for `sort="name"`, `desc`
  otherwise, as in search.
- `revenue_max` on the insolvency feed is documented as inclusive, like
  `revenue_min`.

## 1.6.0 (2026-12-04)

Regenerated from the updated API contract. Additive, non-breaking.

**Ireland, Spain and Czechia**

- Irish (`IE`, register type `IE-CRO`), Spanish (`ES`, `ES-RM`) and Czech
  (`CZ`, `CZ-VR`) companies are now available through the API: search,
  autocomplete, company profiles and the feeds accept and return them.
  `Country`, `country_code` and `RegisterType` carry `CZ` and `CZ-VR`, and
  `rechtsform` adds the Czech legal forms (for example
  `'Společnost s ručením omezeným'`, `'Akciová společnost'`).
- Company profiles include `cz_register` for Czech companies: identification
  number (IČO), register part, file number and court, registration and
  deletion dates, objects of business, activity codes and the employee size
  class.
- For Irish companies, `industry_categorization.wz_2025_codes` entries carry
  `register_industry`: the register's own NACE Rev. 2 class (`code`, `title`,
  `source` — `declared` or `derived`).
- `es_register.status_kind` adds `moved` (seat moved to another province);
  `register_status_date` is then the first publication for the new register
  sheet.
- Legal status events list the Irish, Spanish and Czech registers and
  gazettes among their `sources`.

**Legal status**

- `legal_status` adds `inactive`: the register shows the company as closed or
  dormant without a deletion, and the company can be reopened. It appears on
  company profiles, search hits and feed companies, and as a `legal_status`
  search filter value. Code that switches exhaustively over `legal_status`
  should handle the new value.

**Shareholders**

- Shareholder rows carry `source`: `gesellschafterliste` (the default) or
  `register` for the partners of a KG read from the commercial register, with
  their `role` (limited or general partner).

## 1.5.0

Regenerated from the updated API contract. **Additive, non-breaking.**

**Coverage and fields**

- UK (GB) companies from Companies House. Search hits, autocomplete hits,
  feed companies and company profiles carry `company_number`; UK legal forms
  (including charity forms) and UK insolvency categories (`Administration`,
  `Winding-up order`, …) are in the vocabularies. Company profiles add
  `uk_filing_status`, `charity`, `payment_practices` and
  `disqualified_officers`. Beneficial owners carry `share_band` and
  `control_types`; ownership edges carry `share_band`.
- Types for the upcoming Irish (`country="IE"`, register type `IE-CRO`) and
  Spanish (`country="ES"`, register type `ES-RM`) coverage, with their legal
  forms; these countries are not yet available through the API. Company profiles add
  `ie_filing_status` and `es_register`, and `data_coverage` lists the data
  areas a register does not publish, with the reason. For these companies
  `get_financials()` returns `coverage` instead of figures and is not charged.
- Company profiles include `attribution` (display it wherever you show the
  data), `founded_at`, `vat_check` (the latest EU VIES check of the VAT
  number), `vat_verified` with `vat_verified_at` and
  `vat_verification_source`, `authorised_signatories` (Prokura,
  Zeichnungsberechtigte), `auditors` (statutory auditors where the register
  names one) and `procurement_notices` (EU public procurement notices naming
  the company as buyer or winner).
- People carry `birth_year`, `birth_month`, `display_name` and `title_after`;
  `date_of_birth` is set only for full dates. Previous registrations include
  `name` and `original_founded_at`.
- History board changes carry a departure `reason`: `dissolution` when the
  member held office until the company was dissolved.

**Search and feeds**

- New `jurisdiction` search filter: the home jurisdiction of UK companies
  incorporated outside the UK, as ISO country codes (`JE`, `KY`, `US`, …);
  country names are accepted too. Any value restricts results to those
  companies.
- New `company_name_match` (`"words"`, the default, or `"prefix"`).
  `company_name` now matches by words and ranks by relevance: a name matches
  when it starts with the query or contains every query word, and legal forms
  in the query are ignored. Pass `company_name_match="prefix"` for a
  prefix-only match.
- `q` tries looser name rewrites when no other reading finds anything.
- The insolvency feed accepts the UK proceeding names in `category` for
  `country="GB"`; `register_court` does not apply to UK companies.

**Financials**

- `get_financials()` takes `fetch_realtime` on both clients. With
  `fetch_realtime=True` the API first checks for new annual accounts — German
  filings via the register, or Companies House accounts for UK companies — and
  the call costs 20 credits instead of 5. Other companies ignore the flag at
  no surcharge. Like every live call it waits at least 150 seconds, takes a
  per-call `timeout`, and is never retried once it may have reached the
  server.

**Live fetches**

- Live fetches use one register check per company per day: a German
  register-file or financials fetch for a company already checked today (UTC)
  is answered from that check, at the realtime price, without a new register
  request.
- A live German register-file or financials fetch that exceeds its time limit
  of about 75 seconds returns stored data with `realtime_fetching_status`
  `platform_unavailable` while the fetch finishes in the background; a retry
  a minute later usually returns the new data. While a register court is
  failing repeatedly, live fetches against it are skipped for a few minutes.
- `fetch_realtime` on `get_company()` and `get_history()` also refreshes UK
  companies from Companies House.

## 1.4.0

Regenerated from the updated API contract. **Additive, non-breaking.**

**Coverage and fields**

- Incomplete German company ids are accepted when they identify exactly one
  company, including ids without a register-number suffix or branch-court
  part. Response bodies always carry the canonical `eu_id`.
- Company profiles include an EU SME declaration and previous registration.
- Financials include a group accounts reference; document coverage includes
  an external document link; shareholder coverage includes an explanation.
- WZ 2025 classifications include their original classification codes and
  titles, plus equivalent codes in other classification systems.

**Financials**

- `get_financials()` takes `scope` (`"entity"`, `"group"`, or both by default)
  to select full histories in `history["by_scope"]`. Entity and group
  statements are kept apart; metrics, line items and summaries identify
  their statement scope.
- `year` (1900–2100) selects one fiscal year in every per-year array.
  `summary` stays on the latest year on record. Combining `year` with
  `years` raises the server's `ValidationError` (422).

**Client behaviour**

- New `AmbiguousCompanyIdError`, a subclass of `ConflictError`, for a 409
  `ambiguous-company-id` problem. Its `.candidates` lists canonical company
  ids, names and deletion flags; it is empty when candidates are absent.
  `CompanyIdCandidate` is exported for typing these entries. Other 409
  conflicts continue to raise `ConflictError`.

## 1.3.0

Regenerated from the updated API contract. **Additive, non-breaking**, except
where noted for `get_financials()`.

**Coverage and fields**

- Austria: `country="AT"`, the Austrian register type (`AT-FB`), Firmenbuch
  courts in `register_court`, the Austrian states in `bundesland`, and
  Austrian legal forms.
- Optional `country` (`DE`, `CH` or `AT`) on autocomplete in both clients;
  autocomplete hits include `registered_seat`.
- Company contact details include `phones` (phone and fax numbers) and
  `primary_email`.
- Financial summaries include `latest_equity`; each year in
  `history["metrics"]` carries its top-level `balance_sheet` and
  `income_statement` positions.
- Error messages fall back to the problem's new `message` field.

**New methods**

- Beta `feed_new_companies(**filters)` and `feed_insolvencies(**filters)`
  methods on sync and async clients, with generated filter and response types.
  Both accept `register_court` (German Registergericht or Austrian Firmenbuch
  court names, repeated values combined with OR); on the insolvency feed it
  filters by the company's register court, not the insolvency court.
- `iter_feed_new_companies` and `iter_feed_insolvencies` drain available pages
  while `has_more` is true, deduplicate event IDs within each run, and expose
  `.next_cursor` after fully consumed pages for resuming, including empty pages.
  Async variants use `async for`.
- `get_lists()` and `get_list(list_id, limit=, cursor=, sort=, sort_direction=)`
  on both clients read your company lists. Both are free.
- `iter_search(..., max_results=None)` on both clients yields every search hit,
  following `next_cursor` with only the cursor and `limit` after the first page,
  and stops at `has_more=False`, `max_results` or 10,000 results. Each page of
  up to 50 results costs 1 credit.
- `create_subscription(**body)` and `test_delivery(**body)` are typed from the
  contract (`SubscriptionCreateRequest`, `SubscriptionTestRequest`) instead of
  `**body: Any`.

**Financials**

- `get_financials()` takes `details`. The API now returns the full line items
  by default; pass `details=False` for the lean response. `include_line_items`
  is deprecated: it emits a `DeprecationWarning` and is sent as `details` (it
  no longer sends `include=line_items`). Calls that passed nothing now receive
  the full line items, as the API does.

**Client behaviour**

- Every request sends `X-FirmenData-Client: python-sdk/<version>`; the
  `User-Agent` stays `firmendata-python/<version>`. The new
  `app_info={"name": ..., "version": ..., "url": ...}` option appends your
  integration to it.
- New `on_response` option: called for every HTTP response with a
  `ResponseInfo` (`status`, `headers`, `request_id`, `credits_charged`). The
  async client also awaits a coroutine callback.
- Realtime calls (`fetch_realtime=True`), document listings and downloads are
  no longer retried after a timeout, a gateway timeout or a connection that
  broke after the request was sent — the server bills them when it finishes,
  so a retry could be billed twice. Their timeout is at least 150 seconds
  (`REALTIME_TIMEOUT`) unless the call passes its own `timeout`, which the
  live-capable methods now accept.
- A `429` whose `Retry-After` exceeds 20 seconds raises `RateLimitError` at
  once, with `retry_after` in seconds, instead of waiting 20 seconds per retry
  and failing anyway.
- The generator toolchain (`datamodel-code-generator`, `black`) is pinned in
  the `dev` extra; CI also runs on Python 3.14.

## 1.2.1

Regenerated from the updated API contract. **Additive, non-breaking:**

- Search filter `company_size` now includes `kleinst`
  (Kleinstkapitalgesellschaft) alongside `klein` and `mittelgross`.
  Its description now references § 267 / § 267a HGB.

## 1.2.0

Regenerated from API contract 1.2.0. **Additive, non-breaking:**

- Required `country_code` (`DE` or `CH`) on company detail, search hits
  (including list rows) and autocomplete hits.
- Search filters `country` (single country) and `canton` (multiple Swiss
  canton codes, OR-merged with `bundesland` and `city`); `rechtsform` includes
  Swiss legal forms. Search hits include `registered_seat`, and `sort="name"`
  defaults to ascending.
- `list_documents(eu_id)` on both sync and async clients checks the registry
  live and returns a generated `CompanyDocumentList`, including older DK
  versions, labels, dates, `is_latest`, stored-copy metadata, `is_outdated`,
  `coverage`, `freshness` and `country_code`. Costs 5 credits; Swiss, empty
  and registry-unreachable answers are unbilled.
- `download_document()` accepts `document_id` (`doc_<int>`) from the list for
  a specific DK version, with matching `file_type`. It cannot be combined
  with `file_id` or `fetch_realtime=True`. Download responses include
  `document_id` and `label`.

## 1.0.0

Regenerated from API contract 1.1.0. **Breaking:**

- `CompanyDetail["status"]` is now `legal_status`.
- `CompanyFinancials["id"]` is now `eu_id`.
- `SubscriptionList` and `SubscriptionEventList` return `data` (was `items`)
  plus the standard `pagination` object; `list_events()` takes a `cursor`.
- `get_financials()` is lean by default: pass `include_line_items=True` for the
  P&L / balance-sheet rows; `years` limits the history. Subsidiaries are capped
  at 25 (`subsidiaries_total` has the count).
- `CompanyHistory` uses English keys and ISO dates (see the API reference).
- `APIError.errors` entries are `{"param", "message"}` (were free-form).
- Cursors are signed: pass `next_cursor` back unchanged.
- The API now rejects unknown parameters, unknown values and inverted ranges
  with `ValidationError`.
- `execution_time_ms` is an integer; `Wz2025Score` `score` is 0–1.

New fields include `is_branch`, `register_canton`, `uid` (Swiss companies),
`is_outdated` on documents, and the latest revenue, profit and headcount with
their years in `financial_summary`. Responses carry `X-Credits-Charged`;
answers without data (e.g. no cap table on file) cost no credits.
