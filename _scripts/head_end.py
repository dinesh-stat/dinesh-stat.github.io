"""Find the document's real </head>.

Self-contained blog posts embed large JavaScript libraries (Mermaid, for
example) whose string literals contain "</head>". A plain find/replace can
land inside such a script and break it, so skip every <script>...</script>
block and return the first </head> outside them.
"""

import re

_SCRIPT = re.compile(rb"<script\b[^>]*>.*?</script\s*>", re.S | re.I)
_HEAD_END = re.compile(rb"</head\s*>", re.I)


def head_end(data: bytes) -> int:
    """Byte offset of the real </head>, or -1 if there is none."""
    pos = 0
    for m in _SCRIPT.finditer(data):
        hit = _HEAD_END.search(data, pos, m.start())
        if hit:
            return hit.start()
        pos = m.end()
    hit = _HEAD_END.search(data, pos)
    return hit.start() if hit else -1
