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
        "https://playwright.dev/docs/api/class-playwright#",
        "https://playwright.dev/docs/api/class-test",
        "https://playwright.dev/docs/api/class-playwright",
        "https://playwright.dev/docs/api/class-apirequest",
        "https://playwright.dev/docs/api/class-apirequestcontext",
        "https://playwright.dev/docs/api/class-apiresponse",
        "https://playwright.dev/docs/api/class-accessibility",
        "https://playwright.dev/docs/api/class-browser",
        "https://playwright.dev/docs/api/class-browsercontext",
        "https://playwright.dev/docs/api/class-browserserver",
        "https://playwright.dev/docs/api/class-browsertype",
        "https://playwright.dev/docs/api/class-cdpsession",
        "https://playwright.dev/docs/api/class-clock",
        "https://playwright.dev/docs/api/class-consolemessage",
        "https://playwright.dev/docs/api/class-coverage",
        "https://playwright.dev/docs/api/class-dialog",
        "https://playwright.dev/docs/api/class-download",
        "https://playwright.dev/docs/api/class-elementhandle",
        "https://playwright.dev/docs/api/class-filechooser",
        "https://playwright.dev/docs/api/class-frame",
        "https://playwright.dev/docs/api/class-framelocator",
        "https://playwright.dev/docs/api/class-jshandle",
        "https://playwright.dev/docs/api/class-keyboard",
        "https://playwright.dev/docs/api/class-locator",
        "https://playwright.dev/docs/api/class-logger",
        "https://playwright.dev/docs/api/class-mouse",
        "https://playwright.dev/docs/api/class-page",
        "https://playwright.dev/docs/api/class-request",
        "https://playwright.dev/docs/api/class-response",
        "https://playwright.dev/docs/api/class-route",
        "https://playwright.dev/docs/api/class-selectors",
        "https://playwright.dev/docs/api/class-timeouterror",
        "https://playwright.dev/docs/api/class-touchscreen",
        "https://playwright.dev/docs/api/class-tracing",
        "https://playwright.dev/docs/api/class-video",
        "https://playwright.dev/docs/api/class-weberror",
        "https://playwright.dev/docs/api/class-websocket",
        "https://playwright.dev/docs/api/class-websocketroute",
        "https://playwright.dev/docs/api/class-worker",
        "https://playwright.dev/docs/api/class-apiresponseassertions",
        "https://playwright.dev/docs/api/class-genericassertions",
        "https://playwright.dev/docs/api/class-locatorassertions",
        "https://playwright.dev/docs/api/class-pageassertions",
        "https://playwright.dev/docs/api/class-snapshotassertions",
        "https://playwright.dev/docs/api/class-fixtures",
        "https://playwright.dev/docs/api/class-fullconfig",
        "https://playwright.dev/docs/api/class-fullproject",
        "https://playwright.dev/docs/api/class-location",
        "https://playwright.dev/docs/api/class-testconfig",
        "https://playwright.dev/docs/api/class-testinfo",
        "https://playwright.dev/docs/api/class-testinfoerror",
        "https://playwright.dev/docs/api/class-testoptions",
        "https://playwright.dev/docs/api/class-testproject",
        "https://playwright.dev/docs/api/class-teststepinfo",
        "https://playwright.dev/docs/api/class-workerinfo",
        "https://playwright.dev/docs/api/class-reporter",
        "https://playwright.dev/docs/api/class-suite",
        "https://playwright.dev/docs/api/class-testcase",
        "https://playwright.dev/docs/api/class-testerror",
        "https://playwright.dev/docs/api/class-testresult",
        "https://playwright.dev/docs/api/class-teststep",
        "https://playwright.dev/docs/api/class-android",
        "https://playwright.dev/docs/api/class-androiddevice",
        "https://playwright.dev/docs/api/class-androidinput",
        "https://playwright.dev/docs/api/class-androidsocket",
        "https://playwright.dev/docs/api/class-androidwebview",
        "https://playwright.dev/docs/api/class-electron",
        "https://playwright.dev/docs/api/class-electronapplication"
    ]
    output_file = Path("output.md")
    urls_to_markdown(urls, output_file)


if __name__ == "__main__":
    main()