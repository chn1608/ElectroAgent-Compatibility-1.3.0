import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from electroagent.provider import Provider
from electroagent.state import State
from electroagent.workspace import Workspace

class PortableTests(unittest.TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.ws=Workspace(self.root,self.root/'backup')

    def test_windows_paths_rejected_on_every_platform(self):
        for path in ('C:/temp/file','C:\\temp\\file','//server/share','../escape','a/../b',
                     'NUL.txt','COM1','a:stream','bad.','bad ','x\x01y'):
            with self.subTest(path=path),self.assertRaises(ValueError):
                self.ws.path(path)

    def test_relative_separator_normalization(self):
        self.assertEqual(self.ws.path('folder\\file.txt'),self.root/'folder'/'file.txt')
        self.assertEqual(self.ws.path('folder/file.txt'),self.root/'folder'/'file.txt')

    def test_session_credentials_are_bound_and_never_written(self):
        p=Provider(State(self.root/'state'))
        p.persistent=False
        self.assertEqual(p.configure({'key':'fixture-secret'})['key_storage'],'session')
        self.assertEqual(p._read(p.config()),'fixture-secret')
        self.assertFalse(p.configure({'provider':'OpenAI 兼容','base_url':'https://example.invalid/v1'})['has_key'])
        self.assertTrue(p.configure({'provider':'DeepSeek','base_url':'https://api.deepseek.com'})['has_key'])
        for f in self.root.rglob('*'):
            if f.is_file():
                self.assertNotIn(b'fixture-secret',f.read_bytes())
        p.configure({'clear_key':True})
        self.assertFalse(p.public()['has_key'])
