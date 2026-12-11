import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


def fetch_job_page(url):

    try:

        # -----------------------------
        # BASIC URL VALIDATION
        # -----------------------------

        parsed_url = urlparse(url)

        if parsed_url.scheme not in ["http", "https"]:
            return {
                "success": False,
                "text": "",
                "status_code": None,
                "error": "Invalid URL scheme."
            }

        if not parsed_url.netloc:
            return {
                "success": False,
                "text": "",
                "status_code": None,
                "error": "Invalid URL."
            }


        # -----------------------------
        # REQUEST WEBPAGE
        # -----------------------------

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "Chrome/153.0 Safari/537.36"
                )
            },
            allow_redirects=True
        )


        response.raise_for_status()


        # -----------------------------
        # CHECK CONTENT TYPE
        # -----------------------------

        content_type = response.headers.get(
            "Content-Type",
            ""
        ).lower()

        if "text/html" not in content_type:

            return {
                "success": False,
                "text": "",
                "status_code": response.status_code,
                "error": "The URL does not contain an HTML webpage."
            }


        # -----------------------------
        # PARSE HTML
        # -----------------------------

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )


        # -----------------------------
        # REMOVE UNNECESSARY ELEMENTS
        # -----------------------------

        for element in soup(
            [
                "script",
                "style",
                "noscript",
                "svg",
                "iframe"
            ]
        ):

            element.decompose()


        # -----------------------------
        # EXTRACT PAGE TEXT
        # -----------------------------

        text = soup.get_text(
            separator=" ",
            strip=True
        )


        # -----------------------------
        # CLEAN EXTRA SPACES
        # -----------------------------

        text = " ".join(
            text.split()
        )


        # -----------------------------
        # LIMIT CONTENT
        # -----------------------------

        text = text[:20000]


        # -----------------------------
        # EMPTY PAGE CHECK
        # -----------------------------

        if not text:

            return {
                "success": False,
                "text": "",
                "status_code": response.status_code,
                "error": "No readable job content was found on the webpage."
            }


        # -----------------------------
        # RETURN RESULT
        # -----------------------------

        return {
            "success": True,
            "text": text,
            "status_code": response.status_code,
            "final_url": response.url
        }


    # -----------------------------
    # REQUEST ERROR
    # -----------------------------

    except requests.RequestException as error:

        return {
            "success": False,
            "text": "",
            "status_code": None,
            "error": str(error)
        }


    # -----------------------------
    # UNEXPECTED ERROR
    # -----------------------------

    except Exception as error:

        return {
            "success": False,
            "text": "",
            "status_code": None,
            "error": str(error)
        }