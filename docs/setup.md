# GitHub profile setup

## First run

1. Push this repository to its existing `main` branch when you are ready.
2. In **Settings ? Actions ? General**, allow Actions and set workflow permissions to **Read and write permissions** if repository policy requires that setting. The workflows request `contents: write` explicitly.
3. Run **Update profile statistic cards** and **Generate contribution snake** from the Actions tab. The stats workflow commits six theme-specific cards to `main`; the snake workflow publishes two SVGs to the `output` branch.
4. Confirm both runs succeed. No personal access token is required; each workflow uses the repository-provided `GITHUB_TOKEN` and does not expose it in files.

The workflows also refresh on a daily schedule (stats) and every 12 hours (snake). Scheduled GitHub Actions can be delayed by GitHub.

## Profile details still needed

Project repository URLs and descriptions for Mizan, Karni, and Daret, plus real portfolio and Instagram links. The portfolio is marked in progress; no guessed destinations are linked.


## Optional interactive portrait demo

`interactive-preview.html` is a standalone canvas page with pointer-reactive pixels. GitHub README image embeds cannot run pointer JavaScript, and GitHub does not animate SVGs in rendered repository views. The `pages.yml` workflow publishes a small site containing only the demo and its portrait asset.

To publish it, open **Settings > Pages** and choose **GitHub Actions** as the build and deployment source. Then push to `main` or run **Publish interactive portrait demo** in Actions. The page will be available at `https://amajjoute.github.io/amajjoute/` after the deployment succeeds. The workflow uses GitHub's Pages artifact and deployment actions with `pages: write` and `id-token: write` permissions.
