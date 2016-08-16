#!/usr/bin/env python
import sys
import json
import codecs

pyout   =   codecs.getwriter('utf-8')(sys.stdout)
pyin    =   codecs.getreader('utf-8')(sys.stdin)

def main():
    data    =   json.load(pyin)
    json.dump(data, pyout, ensure_ascii = False, sort_keys = True, indent = 4)

if __name__ == "__main__":
    main()
