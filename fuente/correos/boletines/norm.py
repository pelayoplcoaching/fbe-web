import re, sys
def norm(t):
    t = re.sub(r'=\s*\n\s*"', '="', t)                 # attr="..." across lines
    t = re.sub(r'"\s*\n\s*(?=[a-z-]+=)', '" ', t)       # attrs on new line
    t = re.sub(r'>\s+<', '>\n<', t)                     # one tag per line
    t = re.sub(r'(<(?!/)[^>]*>)\s*\n\s+(?=[^<\s])', r'\1', t)   # leading space after opening tag
    t = re.sub(r'(</[a-z0-9]+>)\s*\n\s+(?=[^<\s])', r'\1 ', t)  # keep one space after closing tag
    t = re.sub(r'(?<=[^>\s])\s*\n\s*</', '</', t)       # trailing space in text
    t = re.sub(r'(?<=[^>\n])[ \t]*\n[ \t]*(?=[^<\n])', ' ', t)  # wrapped text
    return t
if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    open(dst, 'w').write(norm(open(src).read()))
