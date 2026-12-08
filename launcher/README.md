# PC Remote Commander launcher

Current version: **0.7.0-beta.51.11** (official). The published launcher is the [`pcremotecommander` npm package](https://www.npmjs.com/package/pcremotecommander).

On the computer you want to connect, with Node.js 20 or newer, run:

```powershell
npx --yes pcremotecommander@beta setup
```

The launcher downloads a fixed, versioned runtime from the [PCRC website](https://pc-remote-commander.pcremotecommander.workers.dev/), verifies its pinned SHA-256 before unpacking or running it, and caches it in your user profile. The Windows runtime includes Python. Setup opens a matching-code approval page, then keeps PCRC running in the background and starts it at each sign-in.

Just trying it once? On Windows, run `npx --yes pcremotecommander@beta` without `setup`. PCRC then runs only in that terminal window and stops when you close it; nothing stays installed in the background.

On Linux and macOS, the same command runs the full setup. See the [installation guide](../docs/install.md).
