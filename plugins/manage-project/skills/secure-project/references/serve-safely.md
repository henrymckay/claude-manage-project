# Check each request a server takes

- **An API reached from beyond the machine, or one that writes, checks a token for each consumer on every request**, and refuses before it reads the store.
  Compare tokens with `secrets.compare_digest`, so that the timing gives nothing away.
- **The exception is a read-only API over public data whose consumer is a public page**, which can hold no secret: no token, but it answers only a closed set of fixed queries with no SQL from the caller, bounds cost with a cache and the host's request cap, and allows only the page's origin by CORS.
- **A server on the owner's machine with no sign-in checks `Host` on every request and `Origin` on every WebSocket.**
  Binding to `127.0.0.1` keeps out other machines, but not a page open in the owner's browser, which can point its own name there, or open a WebSocket to the port, and read what is served.
  Accept only the names it is reached by (its loopback names and port, and the machine's private-network name when served over Tailscale), and refuse anything else, a repeated header included.
- **Test both**, a foreign `Host` and a foreign `Origin`: a framework's own host check may stop only the first.
  `write-entry-points`' Python reference has a guard that stops both.
