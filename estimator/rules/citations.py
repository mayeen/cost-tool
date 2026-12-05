from urllib.parse import quote


def text_fragment_url(url, text):
    encoded = quote(text, safe="").replace("-", "%2D")     # quote() doesn't encodes "-"
    return f"{url}#:~:text={encoded}"


def cite(sources, entry):
    if isinstance(entry, str):
        return sources[entry]
    key, text = entry
    source = sources[key]
    return {
        "title": source["title"],
        "url": text_fragment_url(source["url"], text),
    }