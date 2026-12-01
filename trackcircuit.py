#!/usr/bin/python3

import argparse

parser = argparse.ArgumentParser()

parser.add_argument('-d', '--domain')

args = parser.parse_args()
print(args.domain)


