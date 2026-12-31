# Set up and renew a money account's key

For any key in reach of money (`SKILL.md`, Hold a credential for an account with money in it, whose limits all hold here).

- **A key that can trade is a second one**, created only when a signed decision names it.
- **Where writing is the job**, as for a pipeline loading a database billed by use, the write key belongs to a service account that owns only the project's data, with a spending cap or no payment method where that is offered; every other consumer stays read-only.
- **Tie it to an address** with an IP allow-list where that is offered, so the job runs on the owner's machine, not on a hosted runner whose address changes.
- **Keep it out of the checkout**, never in its `.env`, since a checkout is copied, synced and archived: the operating system's keychain on a machine, read with `keyring.get_password` where the program is put together; the host's secret store on a host.
- **Renew it at the longest life the provider allows or every 90 days**, whichever comes first, and give its next date in `DEPENDENCIES.md` beside its store.
  The 90 days is a preference: it bounds how long an unnoticed leak stays open.
- **Build against a sandbox or paper account** where there is one, so that no test can move real money.
