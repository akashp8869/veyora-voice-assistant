import re


def split_markdown(text: str, max_chars: int = 1200, overlap: int = 200):
    paragraphs = re.split(r"\n\s*\n", text)
    chunks = []
    buf = ""

    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        if len(buf) + len(p) + 2 <= max_chars:
            buf = (buf + "\n\n" + p).strip()
        else:
            if buf:
                chunks.append(buf)
            if len(p) > max_chars:
                sents = re.split(r"(?<=[.!?])\s+", p)
                cur = ""
                for s in sents:
                    if len(cur) + len(s) + 1 <= max_chars:
                        cur = (cur + " " + s).strip()
                    else:
                        if cur:
                            chunks.append(cur)
                        cur = s
                if cur:
                    chunks.append(cur)
                buf = ""
            else:
                buf = p

    if buf:
        chunks.append(buf)

    overlapped = []
    for i, c in enumerate(chunks):
        prev = chunks[i - 1][-overlap:] if i > 0 else ""
        overlapped.append((prev + "\n" + c).strip() if prev else c)

    return [{"text": c, "start": i} for i, c in enumerate(overlapped)]
