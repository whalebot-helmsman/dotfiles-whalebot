#!/usr/bin/env python
import sys
import json

def main():
    data    =   json.load(sys.stdin)
    json.dump(data, sys.stdout, ensure_ascii = False, sort_keys = True, indent = 4)

if __name__ == "__main__":
    main()
