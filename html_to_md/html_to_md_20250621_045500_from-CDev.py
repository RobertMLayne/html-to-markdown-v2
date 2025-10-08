#!/usr/bin/env python3
"""
html_to_md.py

Fetch a list of web pages and convert their HTML to Markdown,
appending each to a single output file with URL headers.
"""

import logging
from pathlib import Path
from typing import List

import requests
from markdownify import markdownify

# Configure module‐level logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)


def fetch_html(url: str, timeout: int = 10) -> str:
    """
    Fetch the HTML content at `url`.
    
    :param url: The URL to fetch.
    :param timeout: How many seconds to wait for a response.
    :return: The HTML text.
    :raises requests.RequestException: on network or HTTP errors.
    """
    logger.debug(f"GET {url}")
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    return response.text


def urls_to_markdown(urls: List[str], output_path: Path) -> None:
    """
    For each URL in `urls`, fetch its HTML, convert to Markdown,
    and append it to `output_path` with a level-2 header.
    
    :param urls: List of URLs to process.
    :param output_path: Path to the `.md` file to write.
    """
    # Remove exact duplicates, preserve order
    seen = set()
    unique_urls = [u for u in urls if not (u in seen or seen.add(u))]

    with output_path.open("w", encoding="utf-8") as out_file:
        for url in unique_urls:
            out_file.write(f"## {url}\n\n")
            try:
                html = fetch_html(url)
                md = markdownify(html)
                out_file.write(md)
            except requests.RequestException as ex:
                logger.warning(f"Failed to fetch {url}: {ex}")
                out_file.write(f"_FAILED to fetch:_ {ex}\n")
            out_file.write("\n\n---\n\n")
    logger.info(f"Markdown written to {output_path}")


def main() -> None:
    """Define your list of URLs and kick off the conversion."""

    urls = [
        "https://developers.cloudflare.com/pages/",
        "https://developers.cloudflare.com/pages/configuration/branch-build-controls",
        "https://developers.cloudflare.com/pages/configuration/build-caching",
        "https://developers.cloudflare.com/pages/configuration/build-configuration",
        "https://developers.cloudflare.com/pages/configuration/build-image",
        "https://developers.cloudflare.com/pages/configuration/build-watch-paths",
        "https://developers.cloudflare.com/pages/configuration/custom-domains",
        "https://developers.cloudflare.com/pages/configuration/debugging-pages",
        "https://developers.cloudflare.com/pages/configuration/deploy-hooks",
        "https://developers.cloudflare.com/pages/configuration/early-hints",
        "https://developers.cloudflare.com/pages/configuration/git-integration",
        "https://developers.cloudflare.com/pages/configuration/git-integration/github-integration",
        "https://developers.cloudflare.com/pages/configuration/git-integration/gitlab-integration",
        "https://developers.cloudflare.com/pages/configuration/git-integration/troubleshooting",
        "https://developers.cloudflare.com/pages/configuration/headers",
        "https://developers.cloudflare.com/pages/configuration/monorepos",
        "https://developers.cloudflare.com/pages/configuration/preview-deployments",
        "https://developers.cloudflare.com/pages/configuration/redirects",
        "https://developers.cloudflare.com/pages/configuration/api",
        "https://developers.cloudflare.com/pages/configuration/rollbacks",
        "https://developers.cloudflare.com/pages/configuration/serving-pages",
        "https://developers.cloudflare.com/pages/functions",
        "https://developers.cloudflare.com/pages/functions/get-started",
        "https://developers.cloudflare.com/pages/functions/routing",
        "https://developers.cloudflare.com/pages/functions/api-reference",
        "https://developers.cloudflare.com/pages/functions/middleware",
        "https://developers.cloudflare.com/pages/functions/wrangler-configuration",
        "https://developers.cloudflare.com/pages/functions/local-development",
        "https://developers.cloudflare.com/pages/functions/bindings",
        "https://developers.cloudflare.com/pages/functions/typescript",
        "https://developers.cloudflare.com/pages/functions/advanced-mode",
        "https://developers.cloudflare.com/pages/functions/metrics",
        "https://developers.cloudflare.com/pages/functions/debugging-and-logging",
        "https://developers.cloudflare.com/pages/functions/pricing",
        "https://developers.cloudflare.com/pages/functions/module-support",
        "https://developers.cloudflare.com/pages/functions/smart-placement",
        "https://developers.cloudflare.com/pages/functions/source-maps",
        "https://developers.cloudflare.com/pages/tutorials",
        "https://developers.cloudflare.com/pages/demos",
        "https://developers.cloudflare.com/pages/how-to/custom-branch-aliases",
        "https://developers.cloudflare.com/pages/how-to/add-custom-http-headers",
        "https://developers.cloudflare.com/pages/how-to/deploy-a-wordpress-site",
        "https://developers.cloudflare.com/pages/how-to/web-analytics",
        "https://developers.cloudflare.com/pages/how-to/enable-zaraz",
        "https://developers.cloudflare.com/pages/how-to/npm-private-registry",
        "https://developers.cloudflare.com/pages/how-to/preview-with-cloudflare-tunnel",
        "https://developers.cloudflare.com/pages/how-to/redirect-to-custom-domain",
        "https://developers.cloudflare.com/pages/how-to/www-redirect",
        "https://developers.cloudflare.com/pages/how-to/build-commands-branches",
        "https://developers.cloudflare.com/pages/how-to/use-direct-upload-with-continuous-integration",
        "https://developers.cloudflare.com/pages/how-to/use-worker-for-ab-testing-in-pages",
        "https://developers.cloudflare.com/pages/platform/limits",
        "https://developers.cloudflare.com/workers/platform/storage-options",
        "https://developers.cloudflare.com/pages/platform/changelog",
        "https://developers.cloudflare.com/pages/platform/known-issues",
        "https://developers.cloudflare.com/workers/static-assets/migrate-from-pages",
        "https://developers.cloudflare.com/pages",
        "https://developers.cloudflare.com/pages",
        "https://developers.cloudflare.com/pages/tutorials",
        "https://developers.cloudflare.com/pages/demos",
        "https://developers.cloudflare.com/workers/static-assets/migrate-from-pages"
    ]
    output_file = Path("output.md")
    urls_to_markdown(urls, output_file)


if __name__ == "__main__":
    main()