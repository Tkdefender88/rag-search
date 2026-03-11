#!/usr/bin/env python3

import argparse
import json
from lib.keyword_search import search_command

def main() -> None:
    parser = argparse.ArgumentParser(description='Keyword search CLI')
    subparsers = parser.add_subparsers(dest='command', help="Available commands")

    search_parser = subparsers.add_parser('search', help='Search movies using BM25')
    search_parser.add_argument('query', help='Search query')

    args = parser.parse_args()

    match args.command:
        case 'search':
            print(f'Searching for: {args.query}')
            search_results = search_command(args.query)
            for i, res in enumerate(search_results, 1):
                print(f'{i}. {res["title"]}')
        case _:
            parser.print_help()


if __name__ == '__main__':
    main()
