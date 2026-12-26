import struct, os

OUT_DIR = "/tmp/work/base/smali_classes3/com/oclock/liquidglass"

def esc(s):
    out = []
    for ch in s:
        o = ord(ch)
        if ch == '"': out.append('\\"')
        elif ch == '\\': out.append('\\\\')
        elif ch == '\n': out.append('\\n')
        elif ch == '\r': out.append('\\r')
        elif ch == '\t': out.append('\\t')
        elif o < 0x20 or o > 0x7e: out.append('\\u%04x' % o)
        else: out.append(ch)
    return '"' + ''.join(out) + '"'

def fhex(x):
    bits = struct.unpack('<I', struct.pack('<f', x))[0]
    return '0x%08x' % bits

def write_class(name, text):
    path = os.path.join(OUT_DIR, name + ".smali")
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print("wrote", path)

def cls(name):
    return "Lcom/oclock/liquidglass/%s;" % name

def L(name):  # short type ref
    return cls(name)
