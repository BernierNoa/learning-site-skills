import copy
import hashlib
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from progress_server import Store, handler_for
from restore_progress import restore


class ProgressTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / 'progress.sqlite3'
        self.store = Store(self.db, 'course-a')
        self.state = {'version': 1, 'modules': {}, 'rewards': {}}
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), handler_for(self.store, 'https://learn.example', '/api/progress'))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = 'http://127.0.0.1:%s/api/progress' % self.server.server_port

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.temp.cleanup()

    def request(self, data=None, user='alice', origin='https://learn.example'):
        headers = {'Content-Type': 'application/json', 'Origin': origin}
        if user:
            headers['X-Learning-User'] = user
        req = urllib.request.Request(self.url, data=json.dumps(data).encode() if data is not None else None, headers=headers)
        try:
            with urllib.request.urlopen(req) as response:
                return response.status, json.load(response)
        except urllib.error.HTTPError as error:
            return error.code, json.load(error)

    def payload(self, revision=0):
        return {'accountId': hashlib.sha256(b'alice').hexdigest(), 'courseId': 'course-a', 'revision': revision, 'state': self.state}

    def test_atomic_revision_conflict_keeps_first_write(self):
        self.assertEqual(self.request(self.payload())[0], 200)
        self.state['lastModule'] = 'changed'
        self.assertEqual(self.request(self.payload())[0], 409)
        self.assertNotIn('lastModule', self.store.read('alice')['state'])
        self.assertEqual(self.request(self.payload(1))[0], 200)

    def test_users_courses_and_restart_are_separate(self):
        self.request(self.payload())
        self.assertIsNone(self.request(user='bob')[1]['state'])
        self.assertEqual(Store(self.db, 'course-a').read('alice')['revision'], 1)
        self.assertIsNone(Store(self.db, 'course-b').read('alice')['state'])
        wrong = self.payload(); wrong['courseId'] = 'course-b'
        self.assertEqual(self.request(wrong)[0], 400)

    def test_identity_origin_and_format_are_required(self):
        self.assertEqual(self.request(user=None)[0], 401)
        self.assertEqual(self.request(self.payload(), origin='https://other.example')[0], 403)
        data = self.payload(); data['state'] = {'version': 99}
        self.assertEqual(self.request(data)[0], 400)
        self.assertIsNone(self.store.read('alice')['state'])

    def test_restoration_preserves_scores_and_answers(self):
        module = {'active': {'signature': 'current', 'responses': {'q': 1}}, 'history': [{'score': 2}]}
        data = {'format': 'learning-progress', 'version': 1, 'courseId': 'course-a', 'state': {'version': 1, 'modules': {'m': copy.deepcopy(module)}, 'rewards': {'q': 5}}}
        restored = restore(data, 'm', 'Requested recovery')
        after = restored['state']['modules']['m']
        self.assertEqual(after['active'], module['active'])
        self.assertEqual(after['history'], module['history'])
        self.assertEqual(after['restored']['signature'], 'current')
        self.assertEqual(restored['state']['rewards'], {'q': 5})
        with self.assertRaises(ValueError):
            restore(data, 'm', '')


if __name__ == '__main__':
    unittest.main()
