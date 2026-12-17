"""Send one EDA question to the local model or an explicitly selected API."""

import argparse
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--base-url", default="http://127.0.0.1:8080/v1")
    parser.add_argument("--model", default="Ketupa-EDA-Lite-1.5b")
    args = parser.parse_args()
    base = urlsplit(args.base_url)
    if (base.username or base.password or base.query or base.fragment or
            not base.hostname or not base.path.rstrip("/").endswith("/v1") or
            not (base.scheme == "https" or
                 (base.scheme == "http" and base.hostname in {"127.0.0.1", "localhost", "::1"}))):
        parser.error("Provide an HTTPS /v1 Base URL, or a local loopback HTTP /v1 Base URL.")

    headers = {"Content-Type": "application/json"}
    if key := os.environ.get("KETUPA_API_KEY"):
        headers["Authorization"] = f"Bearer {key}"
    payload = {
        "model": args.model,
        "messages": [
            {"role": "system", "content": (
                "你是 Ketupa EDA 只读参谋。版本、输入和参数缺失时请明确标出；"
                "区分网表草稿、实际执行和真实求解结果。不要声称执行了未执行的操作。"
            )},
            {"role": "user", "content": args.question},
        ],
        "max_tokens": 256,
        "stream": False,
    }
    req = Request(args.base_url.rstrip("/") + "/chat/completions",
                  data=json.dumps(payload).encode("utf-8"), headers=headers)
    opener = build_opener(ProxyHandler({}), NoRedirect())
    try:
        with opener.open(req, timeout=180) as response:
            answer = json.load(response)["choices"][0]["message"]["content"]
    except HTTPError as exc:
        parser.exit(1, f"API returned HTTP {exc.code}; check the address and client settings.\n")
    except (URLError, TimeoutError, ValueError, KeyError, IndexError, TypeError):
        parser.exit(1, "Could not get a compatible chat response; check the model server.\n")
    print(answer)


if __name__ == "__main__":
    main()
