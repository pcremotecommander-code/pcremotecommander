# Security, privacy and beta terms

Pair only computers you own or administer. New standard setup requests file, command, browser and desktop control, and enables it only after explicit browser approval. A saved read-only grant is never silently upgraded.

- Sign in with your own PCRC account (email or GitHub). Device selection and routing are account-scoped.
- Compare the short-lived pairing code on both screens and approve only a connection you started. Device-key possession is also required.
- MCP clients use OAuth; control requires `pcrc:control` and matching device capabilities. Sensitive commands and operations retain their action checks.
- Full control uses your Windows account, not automatic administrator privileges. Commands may reach outside the workspace; screenshots may show private information.
- PCRC runs in the background after setup. To stop it, right-click the PCRC tray icon and choose Exit (it starts again at your next sign-in). Pause AI access blocks new requests; Revoke invalidates the device key and ends any AI commands still running. Account deletion is available from Account & privacy, subject to the displayed subscription requirements.
- HTTPS/WSS encrypt transport. The gateway can process requests for authorization and routing; this is not opaque end-to-end encryption. Your AI provider may receive tool results.
- The owner console reports status and subscription metadata without cross-account control of users' computers.

Use disposable files during beta testing, keep backups and review actions. Do not use the service for unauthorized access or unlawful activity. No production availability guarantee is offered. Payments are processed by Paddle.

Full policies: [Terms](https://pc-remote-commander.pcremotecommander.workers.dev/terms/), [Privacy](https://pc-remote-commander.pcremotecommander.workers.dev/privacy/), [Refunds](https://pc-remote-commander.pcremotecommander.workers.dev/refunds/).

Report concerns privately to [pcremotecommander@gmail.com](mailto:pcremotecommander@gmail.com). Do not send passwords, tokens, keys, private files or identity documents. This repository is a public documentation/launcher repository; it does not publish private service configuration or user records.

