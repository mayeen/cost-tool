from urllib.parse import quote


def encode(text):
    return quote(text, safe="").replace("-", "%2D")     # quote() doesn't encodes "-"
#    return f"{url}#:~:text={encoded}"


def cite(sources, entry):
    if isinstance(entry, str):
        return sources[entry]
    key, *texts = entry
    source = sources[key]
    fragment = ",".join(encode(t) for t in texts)
    return {
        "title": source["title"],
        "url": f"{source['url']}#:~:text={fragment}",
    }