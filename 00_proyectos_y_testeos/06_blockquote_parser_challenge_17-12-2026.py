def parse_blockquote(markdown):
    n = len(markdown)
    i = 0

    while i < n and markdown[i] == ' ':
        i += 1

    if i >= n or markdown[i] != ''>'':
        return markdown

    i += 1
    start_spaces = i
    while i < n and markdown[i] == " ":
        i += 1

    if i == start_spaces:
        return markdown

    return f"<blockquote>{markdown[i:]}</blockquote>"
