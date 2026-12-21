# Herdr for A0 Lite

[![A0 Lite Plugin](https://api.agent-zero.ai/lite/plugins/badge.svg?repo=IliaFF/a0_lite_Herdr_plugin)](https://www.agent-zero.ai/p/lite/plugins/?repo=IliaFF/a0_lite_Herdr_plugin)

Run [Agent Zero Lite](https://github.com/agent0ai/a0lite) inside [Herdr](https://herdr.dev/) and it shows up in the agent sidebar as `a0lite`. You can see when it is working and which replies are ready to read, even when you switch to another pane.

## Install

You need A0 Lite and Herdr installed. This plugin was tested with **A0 Lite 0.16.1** and **Herdr 0.9.5**.

1. Run this command in a shell and confirm the installation when prompted:

   ```sh
   a0lite plugins install IliaFF/a0_lite_Herdr_plugin
   ```

   If your A0 Lite command is `a0`, use that in place of `a0lite`.
2. Start A0 Lite in a Herdr pane. If it is already running there, enter `/reload` in A0 Lite.
3. Look for `a0lite` in the Herdr sidebar, or run `herdr agent list` in a shell inside Herdr.

There is nothing to configure in Herdr. The plugin works with whichever model provider you already use and does nothing outside a Herdr pane.

## What the status means

| Status | Meaning |
| --- | --- |
| `idle` | A0 Lite is ready for input. |
| `working` | A0 Lite is answering or running tools for the current turn. |
| `done` | The turn finished and Herdr is marking it as unread. |

When you exit A0 Lite, it disappears from the agent list. If it does not show up after installation, make sure you started it inside a Herdr pane and reloaded any session that was already open.

## Disable or remove

In A0 Lite, enter `/plugins off iliaff/a0_lite_herdr_plugin`, then `/reload`. To uninstall instead, enter `/plugins remove iliaff/a0_lite_herdr_plugin`, then `/reload`.

## License

[MIT](LICENSE)
