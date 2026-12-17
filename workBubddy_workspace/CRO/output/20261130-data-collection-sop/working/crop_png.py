# -*- coding: utf-8 -*-
"""纯标准库 PNG 底部空白裁剪：找到最后一个非白像素行，裁掉其下空白，保留少量边距。
不依赖 PIL；直接处理 IDAT 扫描行（保留原始过滤器字节，不改变过滤链）。"""
import struct, zlib, sys
from pathlib import Path

def read_png(path):
    data = Path(path).read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n', "not png"
    pos = 8
    chunks = []
    idat = bytearray()
    while pos < len(data):
        ln = struct.unpack('>I', data[pos:pos+4])[0]
        typ = data[pos+4:pos+8]
        payload = data[pos+8:pos+8+ln]
        chunks.append((typ, payload))
        if typ == b'IDAT':
            idat += payload
        pos += 12 + ln
        if typ == b'IEND':
            break
    ihdr = next(p for t, p in chunks if t == b'IHDR')
    w, h, depth, color, comp, filt, interlace = struct.unpack('>IIBBBBB', ihdr)
    assert depth == 8 and interlace == 0, f"unsupported depth/interlace {depth}/{interlace}"
    ch = {0:1, 2:3, 3:1, 4:2, 6:4}[color]
    return chunks, w, h, ch, bytes(idat)

def undo_filter(raw, w, h, ch):
    """解压后的 raw 是带过滤器字节的扫描行；返回逐行还原后的字节列表。"""
    stride = w * ch
    out = []
    prev = bytearray(stride)
    pos = 0
    for y in range(h):
        ft = raw[pos]; pos += 1
        line = bytearray(raw[pos:pos+stride]); pos += stride
        if ft == 1:  # Sub
            for i in range(ch, stride):
                line[i] = (line[i] + line[i-ch]) & 0xff
        elif ft == 2:  # Up
            for i in range(stride):
                line[i] = (line[i] + prev[i]) & 0xff
        elif ft == 3:  # Average
            for i in range(stride):
                a = line[i-ch] if i >= ch else 0
                line[i] = (line[i] + ((a + prev[i]) >> 1)) & 0xff
        elif ft == 4:  # Paeth
            for i in range(stride):
                a = line[i-ch] if i >= ch else 0
                b = prev[i]
                c = prev[i-ch] if i >= ch else 0
                p = a + b - c
                pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 0xff
        out.append((ft, bytes(line)))
        prev = line
    return out

def re_filter(lines):
    """用原过滤器字节重新打包扫描行（行内容已是还原后的像素，需重新施加过滤）。"""
    # 简化：全部改用 filter 0 (None)，避免重新计算，体积略增但不影响显示
    out = bytearray()
    for ft, line in lines:
        out.append(0)
        out += line
    return bytes(out)

def crop(path, out, pad=40):
    chunks, w, h, ch, idat = read_png(path)
    raw = zlib.decompress(idat)
    lines = undo_filter(raw, w, h, ch)
    stride = w * ch
    # 从最后一行往前找非白行（阈值：任一通道 < 245 视为非白）
    last = -1
    for y in range(h-1, -1, -1):
        row = lines[y][1]
        nonwhite = any(row[x] < 245 for x in range(0, stride, ch))
        if nonwhite:
            last = y
            break
    if last < 0:
        print(path, "all white, skip"); return
    newh = min(h, last + 1 + pad)
    kept = lines[:newh]
    newraw = re_filter(kept)
    newidat = zlib.compress(newraw, 9)
    # 重建 PNG
    newchunks = []
    for typ, payload in chunks:
        if typ == b'IHDR':
            payload = struct.pack('>IIBBBBB', w, newh, 8, {1:0,3:2,2:4,4:6}[ch], 0, 0, 0)
        if typ == b'IDAT':
            continue
        newchunks.append((typ, payload))
    # 插入单个 IDAT 到 IEND 之前
    final = bytearray(b'\x89PNG\r\n\x1a\n')
    for typ, payload in newchunks:
        if typ == b'IEND':
            final += struct.pack('>I', len(newidat)) + b'IDAT' + newidat + struct.pack('>I', crc32(b'IDAT'+newidat))
        final += struct.pack('>I', len(payload)) + typ + payload + struct.pack('>I', crc32(typ+payload))
    Path(out).write_bytes(final)
    print(f"{Path(path).name}: {w}x{h} -> {w}x{newh} (last nonwhite row {last})")

def crc32(data):
    import binascii
    return binascii.crc32(data) & 0xffffffff

if __name__ == "__main__":
    W = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-data-collection-sop\working")
    for name in ["flow_dc"]:
        crop(W/f"{name}.png", W/f"{name}_crop.png")
