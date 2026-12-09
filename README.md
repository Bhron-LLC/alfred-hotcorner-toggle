<img src="workflow/icon.png" width="128" alt="Toggle Notification Center Hot Corner icon">

# Toggle Notification Center Hot Corner for Alfred

Turn the top-right Hot Corner on or off from Alfred. Type `hotcorner` and press Return.

- If the top-right corner opens Notification Center, the workflow turns it off.
- If it's off (or set to anything else), the workflow sets it to Notification Center.
- The Dock restarts to apply the change, and a notification says which way it went.

Handy when the corner keeps opening Notification Center while you work near the top of the screen, but you still want it most of the time.

## Install

1. Use Alfred with the Powerpack.
2. Download [Toggle-Notification-Center-Hot-Corner.alfredworkflow](../../raw/refs/heads/main/Toggle-Notification-Center-Hot-Corner.alfredworkflow) and open it to import it into Alfred.
3. Open Alfred and type `hotcorner`.

## How it works

`workflow/toggle.zsh` reads the setting with `defaults read com.apple.dock wvous-tr-corner`, writes `12` (Notification Center) or `0` (disabled), and runs `killall Dock`. The other corners and the rest of your Dock settings are left alone.

## FAQ

**How do I quickly turn off the Notification Center Hot Corner on a Mac?**
Type `hotcorner` in Alfred and press Return. It turns the top-right Hot Corner off, and the next time back on, without opening System Settings.

**Why does the corner of my Mac screen keep opening Notification Center?**
That's the top-right Hot Corner. This workflow switches it off while you work near the top of the screen and back on when you want it.

**What exactly does it change?**
Only the top-right Hot Corner. The Dock restarts to apply it, and a notification tells you which way it went.

More Mac tools from Bhron: [bhron.org/productivity](https://bhron.org/productivity/) · [all Bhron projects on GitHub](https://github.com/Bhron-LLC).

## License

MIT, see [LICENSE](LICENSE). Made by [Bhron](https://bhron.org/productivity/#shelf).
