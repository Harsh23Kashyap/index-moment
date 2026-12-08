# Observed interface checks

The first desktop opening and saved comparison were inspected at 1200×900. Phone opening, comparison, array state, event rail, exports and expanded source/method disclosures were inspected at 390×844. Neither measured layout had horizontal document overflow. Screenshots are retained privately under analysis.

All four arm traces reached their saved terminal events for case 104: native 6 events, temporal 10, earlier-length 9 and double-conversion 13. Filter controls returned 36 earlier mismatches, 380 double-conversion mismatches, 88 earlier false admits and 108 source-modeled cases. Search with 99999 produced an empty state; reset restored case 104. Case 1989 retained the exact decimal index 1267650600228229401496703205376. Outcome-only comparison correctly changed double conversion from different to matching in case 104, while still showing list and call effects.

Play/pause, previous/next, range and event-button navigation were exercised. Playback stopped at event 13/13. Event buttons were changed to retain their DOM identity during replay; keyboard Tab and Enter then retained focus and showed a 3px outline. This is a scoped keyboard check, not an exhaustive keyboard audit.

A private QA server returned first-request HTTP 503 errors for cases 104–106, malformed JSON-schema data for case 104, and a failed case index. Retry recovered each route. The initial case-104 error text was read before the asynchronous message populated; the subsequent retry and loaded case were observed. Explicit 503 messages for 105/106, malformed schema and failed index were observed. Loading text is implemented; its transient visual appearance was not separately captured.

Actual JSON and CSV browser downloads for case 104 were compared to the original record: exact JSON bytes, all 13 event rows and all 10 CSV fields. JSON SHA-256 identifies original case bytes; CSV is a derived export. Fresh hosted download checks are separate from this local check.

The first scoped axe report found landmark-complementary-is-top-level on the nested event rail. It was corrected to a labeled section. Corrected desktop and phone checks returned zero violations and zero incomplete checks. The phone report included all three expanded disclosures. Checks cover header, main and footer; the private QA controls are outside that scope. Automated checks do not establish a spoken screen-reader audit.

The first performance-provider response was HTTP 429, before deployment, and is not a performance score. Preserve any later report against its checked release. Spoken screen reader, 200% text zoom, operating-system reduced-motion emulation and exhaustive keyboard operation remain unverified. The code includes reduced-motion CSS and slower finite replay under that preference; this is implementation inspection rather than a claimed OS setting test.

Visual critique: the outcome and cohort read first, followed by a real case. Ruled comparison rows avoid repeated card containers. The array strip encodes actual saved state; no decorative chart or synthetic statistic. Phone comparison rows stack within the viewport. The event landmark and keyboard identity issues were fixed and rechecked. No independent design reviewer was used.
