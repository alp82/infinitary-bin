# infinitary-bin

Arch Linux packaging for the stable [Infinitary desktop app](https://getinfinitary.com/downloads/) on x86_64 and aarch64.

Install from [AUR](https://aur.archlinux.org/packages/infinitary-bin) with `paru -S infinitary-bin`, or clone this repository and run `makepkg -si`. [GitHub Releases](https://github.com/alp82/infinitary-bin/releases) also provide pacman packages and SHA-256 checksums. Install the file for your architecture with `sudo pacman -U ./infinitary-bin-<version>-<revision>-<arch>.pkg.tar.zst`.

The recipe repackages the official Debian binaries and follows upstream's Arch launcher, sandbox permissions, compatibility links and package-channel metadata.

GitHub Actions checks the latest stable upstream release hourly at minute 37 UTC. A new release must have both Debian assets with SHA-256 digests. The updater builds both packages, refreshes .SRCINFO, opens and merges an update PR, then dispatches publication to AUR and GitHub Releases. Maintainers can run either workflow manually. Publishing uses the AUR_SSH_PRIVATE_KEY secret in the aur environment.

Run `python3 -m unittest discover -s tests` and `bash scripts/check.sh` to validate locally with Docker. The clean x86_64 Arch container installs and removes the native package, checks launchers, desktop metadata and linked libraries, and inspects the repackaged ARM64 executable's ELF architecture.
