#!/usr/bin/env python3
"""WordCount — Count words, lines, characters. HamdenTwins Digital. MIT."""
import sys, argparse
V="1.0.0"
def main():
    p = argparse.ArgumentParser(description=f"WordCount v{V}")
    p.add_argument("file",nargs="?",default="-")
    a = p.parse_args()
    text = sys.stdin.read() if a.file=="-" else open(a.file).read()
    words=len(text.split()); lines=text.count('\n')+1; chars=len(text)
    print(f"  Lines: {lines}  Words: {words}  Chars: {chars}")
if __name__=="__main__": main()
