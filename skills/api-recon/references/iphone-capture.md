# iPhone capture and export

## Start with the data

Identify the account and the lists or history the user wants. Look for a supported export or documented read API first. For a one-time backup, a provider export may include records an app never fetches. If the user supplies a capture, go straight to extraction.

Before starting a proxy, search for an existing read-only exporter, client library, or API specification for the exact app. A share link that redirects to an app store does not establish browser access.

For a candidate exporter, check which account sign-in methods it supports, which fields it returns, and whether it labels failed sections as partial. Review the source and pin the version before supplying credentials through the user's approved credential path. For a one-time export, prefer an in-memory session and verified service destinations. If the client can sign in directly and read the requested records, run the export without involving the phone.

## Choose the capture path

- **Free Mac proxy.** Use installed mitmproxy (`mitmdump` for shell automation, `mitmweb` for a local UI). A Mac on Ethernet and an iPhone on Wi-Fi can work if they can reach each other. Start with the same home LAN and bind the proxy to the single interface the phone can reach. A guest network may isolate clients. USB alone does not route the phone's traffic through a desktop HTTP proxy. [Proxy modes](https://docs.mitmproxy.org/stable/concepts/modes/)
- **Existing Proxyman or Charles.** Use the running app's listener address and enable SSL proxying for the selected host. If Proxyman's local MCP is connected, use it for status checks and host-filtered flow discovery. [Proxyman iOS device setup](https://proxyman.com/docs/debug-devices/ios-device) · [Proxyman MCP](https://proxyman.com/docs/mcp) · [Charles iOS setup](https://www.charlesproxy.com/documentation/using-charles/ssl-certificates/)
- **Phone only.** Proxyman for iOS uses a local VPN and can capture on the phone over Wi-Fi or cellular. Have the user save the relevant response bodies or export only the selected flows, then analyze the file locally. [Proxyman for iOS](https://proxyman.com/docs/proxyman-ios/vpn-and-proxyman-certificate)

## Run a scoped session

1. Verify the listener and current host address before giving the user the address and port. For a Mac proxy, have the user set Settings → Wi-Fi → network info → Configure Proxy → Manual. Verify routing by loading the proxy's setup page or viewing a known plain HTTP request. Use a temporary mitmproxy config directory to generate a session CA, or use the CA of the existing proxy. For a newly installed certificate, enable full trust under Settings → General → About → Certificate Trust Settings. Verify decryption with a known HTTPS request for a permitted host. [mitmproxy setup](https://docs.mitmproxy.org/stable/overview/getting-started/) · [Apple certificate trust](https://support.apple.com/en-us/102390)
2. When the API hostname is unknown, leave TLS decryption off and inventory connection hostnames while the user opens one relevant screen. Discard the inventory after identifying the host. Narrow to that host before decrypting or saving payloads. In mitmproxy, use an anchored `allow_hosts` regex, including an optional port, and independently filter any saved flows. Confirm option names with the installed tool's `--options`. [mitmproxy options](https://docs.mitmproxy.org/stable/concepts/options/)
3. Have the user open the relevant list and load pages through the end, then open one detail if the requested fields are absent from the list. Run the listener and handle collection and parsing yourself wherever tools are available. Keep the capture window short. If test HTTPS works and the app still fails, check the filter, VPN, whether the app uses the system proxy, and certificate trust. If app-level trust blocks capture, use an official export or collect through the visible account interface.

## Extract and verify

Keep the capture and CA private in session scratch. For shell capture, use `umask 077` and suppress request dumps. A HAR may include live tokens in headers, cookies, URLs and bodies. Parse locally and emit only the necessary method, hostname, normalized path, response shape and selected export fields. For HAR, read `log.entries[].response.content.text`, decode base64 when declared, and flag missing or truncated bodies before counting records.

For an export, keep only the user's requested records and retain stable source IDs. Enumerate the account's categories, deduplicate across pages, and verify the end of each paginated list. Compare each list against a separate server total or an in-app count when available. If the total is higher, check whether the app's current category settings hide historical records in other documented categories. A successful list can omit detail fields such as visit history or labels. Check the detail responses before calling those fields empty, and report sections that failed or lack an independent count. For repeat exports, use a supported client or capture the app's reads from a freshly signed-in session.

Stop only the listener started for the session. Have the user restore the previous phone proxy or VPN setting and remove any temporary CA profile. Delete scratch captures and temporary CA material after verifying the export.

Credits: [Proxyman HTTPS Capture](https://proxyman.com/docs/skill-md) (capture preflight), [network-debug](https://github.com/kristianvast/opencode-skill-network-debug) (physical-device listener and capture scope).
