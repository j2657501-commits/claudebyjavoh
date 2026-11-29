# Turns U+2011 written by build.js into Word's own non-breaking hyphen element <w:noBreakHyphen/>.
# Usage: python3 nbh_post.py file.docx
import os
import re
import sys
import zipfile

NBH = '\u2011'
TARGETS = ('word/document.xml', 'word/footnotes.xml')


def fix(xml):
    def rep(m):
        txt = m.group(2)
        if NBH not in txt:
            return m.group(0)
        return '<w:noBreakHyphen/>'.join('<w:t xml:space="preserve">%s</w:t>' % seg for seg in txt.split(NBH))
    return re.sub(r'<w:t(\s[^>]*)?>([^<]*)</w:t>', rep, xml)


src = sys.argv[1]
tmp = src + '.tmp'
count = 0
with zipfile.ZipFile(src) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename in TARGETS:
            xml = data.decode('utf-8')
            count += xml.count(NBH)
            data = fix(xml).encode('utf-8')
        zout.writestr(item, data)
os.replace(tmp, src)
print('non-breaking hyphens:', count)
