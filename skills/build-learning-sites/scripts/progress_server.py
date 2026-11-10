#!/usr/bin/env python3
"""Optional private progress backend. Bind loopback behind an authenticated reverse proxy.

The proxy MUST overwrite X-Learning-User with the authenticated identity. Never expose
this server directly. Database is private, outside the static site's document root.
"""
import argparse
import hashlib
import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

LIMIT = 2 * 1024 * 1024


def valid_state(state):
    return (isinstance(state, dict) and type(state.get('version')) is int
            and state['version'] == 1 and isinstance(state.get('modules'), dict)
            and isinstance(state.get('rewards'), dict))


class Store:
    def __init__(self, database, course_id):
        self.database, self.course_id = str(database), course_id
        with sqlite3.connect(self.database) as db:
            db.execute('CREATE TABLE IF NOT EXISTS progress (course TEXT, user TEXT, revision INTEGER, state TEXT, PRIMARY KEY(course,user))')

    def read(self, user):
        with sqlite3.connect(self.database) as db:
            row = db.execute('SELECT revision,state FROM progress WHERE course=? AND user=?', (self.course_id, user)).fetchone()
        return {'accountId': hashlib.sha256(user.encode()).hexdigest(), 'courseId': self.course_id, 'revision': row[0] if row else 0, 'state': json.loads(row[1]) if row else None}

    def write(self, user, revision, state):
        with sqlite3.connect(self.database, isolation_level=None) as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT revision FROM progress WHERE course=? AND user=?', (self.course_id, user)).fetchone()
            current = row[0] if row else 0
            if current != revision:
                db.rollback()
                return None
            db.execute('INSERT OR REPLACE INTO progress VALUES(?,?,?,?)', (self.course_id, user, current + 1, json.dumps(state, allow_nan=False)))
            db.commit()
        return current + 1


def handler_for(store, origin, endpoint):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, data):
            raw = json.dumps(data).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def check(self):
            if self.path != endpoint:
                self.reply(404, {'error': 'endpoint'})
                return None
            user = self.headers.get('X-Learning-User', '').strip()
            if not user or len(user) > 256:
                self.reply(401, {'error': 'authentication required'})
                return None
            return user

        def do_GET(self):
            user = self.check()
            if user:
                self.reply(200, store.read(user))

        def do_POST(self):
            user = self.check()
            if not user:
                return
            if self.headers.get('Origin') != origin:
                return self.reply(403, {'error': 'origin'})
            if self.headers.get_content_type() != 'application/json':
                return self.reply(415, {'error': 'content type'})
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not 0 < size <= LIMIT:
                    return self.reply(413, {'error': 'size'})
                data = json.loads(self.rfile.read(size), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
                if (not isinstance(data, dict) or data.get('courseId') != store.course_id
                        or data.get('accountId') != hashlib.sha256(user.encode()).hexdigest()
                        or type(data.get('revision')) is not int or data['revision'] < 0
                        or not valid_state(data.get('state'))):
                    raise ValueError('incompatible state')
            except (ValueError, UnicodeError, RecursionError):
                return self.reply(400, {'error': 'invalid progress'})
            revision = store.write(user, data['revision'], data['state'])
            if revision is None:
                return self.reply(409, {'error': 'revision conflict'})
            self.reply(200, {'revision': revision})
    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', required=True, type=Path)
    parser.add_argument('--course-id', required=True)
    parser.add_argument('--origin', required=True, help='e.g. https://learn.example.org')
    parser.add_argument('--endpoint', default='/api/learning/progress')
    parser.add_argument('--port', type=int, default=8766)
    args = parser.parse_args()
    origin = urlsplit(args.origin)
    if origin.scheme not in ('http', 'https') or not origin.netloc or origin.path or origin.query or origin.fragment:
        parser.error('--origin requires scheme and authority only')
    if not args.database.parent.is_dir():
        parser.error('create a private database directory outside the web root first')
    os.umask(0o077)
    store = Store(args.database, args.course_id)
    ThreadingHTTPServer(('127.0.0.1', args.port), handler_for(store, args.origin, args.endpoint)).serve_forever()


if __name__ == '__main__':
    main()
