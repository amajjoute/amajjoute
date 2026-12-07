# GitHub profile setup

## First run

1. Push this repository to its existing `main` branch when you are ready.
2. In **Settings ? Actions ? General**, allow Actions and set workflow permissions to **Read and write permissions** if repository policy requires that setting. The workflows request `contents: write` explicitly.
3. Run **Update profile statistic cards** and **Generate contribution snake** from the Actions tab. The stats workflow commits six theme-specific cards to `main`; the snake workflow publishes two SVGs to the `output` branch.
4. Confirm both runs succeed. No personal access token is required; each workflow uses the repository-provided `GITHUB_TOKEN` and does not expose it in files.

The workflows also refresh on a daily schedule (stats) and every 12 hours (snake). Scheduled GitHub Actions can be delayed by GitHub.

## Profile details still needed

Project repository URLs and descriptions for Mizan, Karni, and Daret, plus real portfolio and Instagram links. The portfolio is marked in progress; no guessed destinations are linked.

## Regenerate the banner

Install the dependency from `requirements.txt`, then run `python scripts/generate_banner.py` for the SVG sources and `python scripts/generate_banner_gif.py` for the animated README cards. The GIF assembles the portrait from shuffled pixels, holds the completed image, and repeats.
