# iPhone export

## Start with the data

Identify the account and the lists or history the user wants. Look for a supported export or documented read API first. For a one-time backup, a provider export may include records an app never fetches. If the user supplies a capture, go straight to extraction.

Before starting a proxy, search for an existing read-only exporter, client library, or API specification for the exact app. A share link that redirects to an app store does not establish browser access.

For a candidate exporter, check which account sign-in methods it supports, which fields it returns, and whether it labels failed sections as partial. Review the source and pin the version before supplying credentials through the user's approved credential path. For a one-time export, prefer an in-memory session and verified service destinations. If the client can sign in directly and read the requested records, run the export without involving the phone.

For a fresh recording, use the [mobile traffic capture skill](../../mobile-traffic-capture/SKILL.md). Ask the user to load each relevant list through the last page and open a detail view if needed.

## Extract and verify

Keep the capture and CA private in session scratch. For shell capture, use `umask 077` and suppress request dumps. A HAR may include live tokens in headers, cookies, URLs and bodies. Parse locally and emit only the necessary method, hostname, normalized path, response shape and selected export fields. For HAR, read `log.entries[].response.content.text`, decode base64 when declared, and flag missing or truncated bodies before counting records.

For an export, keep only the user's requested records and retain stable source IDs. Enumerate the account's categories, deduplicate across pages, and verify the end of each paginated list. Compare each list against a separate server total or an in-app count when available. If the total is higher, check whether the app's current category settings hide historical records in other documented categories. A successful list can omit detail fields such as visit history or labels. Check the detail responses before calling those fields empty, and report sections that failed or lack an independent count. For repeat exports, use a supported client or capture the app's reads from a freshly signed-in session.
