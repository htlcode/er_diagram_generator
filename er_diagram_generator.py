#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generates an ER diagram from a MySQL or PostgreSQL database using ERAlchemy.

Required installation:
    pip install eralchemy2 sqlalchemy pymysql psycopg2-binary

Examples:
    python3 er_diagram_generator.py --dbtype mysql --host localhost --port 33061 -u admin -p password -d db
    python3 er_diagram_generator.py --dbtype postgres --host localhost --port 5432 -u admin -p password -d db
"""

from eralchemy2 import render_er
from urllib.parse import quote_plus
import argparse


def build_connection_url(dbtype, args):
    user = quote_plus(args.user)
    password = quote_plus(args.password)
    if dbtype == "mysql":
        return f"mysql+pymysql://{user}:{password}@{args.host}:{args.port}/{args.database}?charset=utf8mb4"
    elif dbtype == "postgres":
        return f"postgresql+psycopg://{user}:{password}@{args.host}:{args.port}/{args.database}"
    raise ValueError("dbtype must be 'mysql' or 'postgres'.")


def main():
    parser = argparse.ArgumentParser(description='Generates an ER diagram for MySQL or PostgreSQL using ERAlchemy.')
    parser.add_argument('--dbtype', choices=['mysql', 'postgres'], required=True, help="Database type: mysql or postgres")
    parser.add_argument('--host', default='localhost')
    parser.add_argument('--port', default=None, type=int)
    parser.add_argument('-u', '--user', required=True)
    parser.add_argument('-p', '--password', required=True)
    parser.add_argument('-d', '--database', required=True)
    parser.add_argument('-o', '--output', default='er_diagram.png',
                        help="Output file path. Supported formats: .png, .pdf, .svg, .er (default: er_diagram.png)")
    args = parser.parse_args()

    if args.port is None:
        args.port = 3306 if args.dbtype == "mysql" else 5432

    url = build_connection_url(args.dbtype, args)

    render_er(url, args.output)
    print(f"✅ ER diagram generated: {args.output}")


if __name__ == "__main__":
    main()
