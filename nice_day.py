#!/usr/bin/env python3
"""
Nice Day
Tool to extract BRR samples from an SPC music file

TIP: Pair this with tools/wav2brr.py -d from lorom-template

Copyright 2026 Damian Yerrick
License: Apache License 2
"""

num_samples = 16

with open("fb-06.spc", "rb") as infp:
    header = infp.read(1<<8)
    aram = infp.read(1<<16)
    registers = infp.read(1<<7)

sources = [registers[x] for x in range(0x04, 0x80, 16)]
sample_dir_base = registers[0x5D] << 8

dirents = [sample_dir_base + i * 4 for i in range(num_samples)]
sample_addrs = [
    (aram[d] | (aram[d + 1] << 8), aram[d + 2] | (aram[d + 3] << 8))
    for d in dirents
]
for sample_id, (start, loopstart) in enumerate(sample_addrs):
    sample_end = start
    for i in range(start, len(aram), 9):
        if aram[i] & 1:
            sample_end = i + 9
            break
    else:
        continue
    print("sample %d is %d bytes at %04x-%04x"
          % (sample_id, sample_end - start, start, sample_end - 1))
    with open("sample%02d.brr" % sample_id, "wb") as outfp:
        outfp.write(aram[start:sample_end])
