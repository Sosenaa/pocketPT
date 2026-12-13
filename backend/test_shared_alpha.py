"""Focused dispatcher verification. Synthetic stores; SDK/network blocked."""
import io,json,time,sys,unittest,os
from types import SimpleNamespace
from unittest.mock import patch
from flask import Flask,jsonify
from werkzeug.test import Client
from werkzeug.wrappers import Response
from coaching.private_alpha.shared import compose
import test_private_alpha as base
import database

class SharedTests(unittest.TestCase):
    setUp=base.AlphaTests.setUp
    def client(self,alpha):
        legacy=Flask('synthetic-production')
        @legacy.get('/api/existing')
        def existing():
            assert database._connection_factory.get() is None,'Alpha DB leaked to production'
            return jsonify(service='synthetic-production',unchanged=True)
        @legacy.get('/api/private-alpha/health')
        def wrong_root():return jsonify(service='synthetic-production')
        return Client(compose(legacy,alpha),Response)
    def test_native_auth_namespace_and_connection_scope_do_not_leak(self):
        from coaching.private_alpha.http import create_preview
        alpha=create_preview(self.store.path,root=self.root,secret='synthetic-shared-secret-not-a-real-secret',native=True,enabled=True,require_https=True)
        client=SharedTests.client(self,alpha)
        health=client.get('/private-alpha/api/private-alpha/health')
        self.assertEqual(health.json['service'],'isolated_private_alpha')
        self.assertEqual(client.get('/api/private-alpha/health').json['service'],'synthetic-production')
        self.assertEqual(client.get('/private-alpha/api/private-alpha/status',base_url='https://alpha.example.invalid').status_code,401)
        r=client.post('/private-alpha/api/private-alpha/mobile/login',base_url='https://alpha.example.invalid',json={'username':'test-owner','password':base.PASSWORD})
        self.assertEqual(r.status_code,200,r.json)
        headers={'Authorization':'Bearer '+r.json['token']}
        self.assertEqual(client.get('/private-alpha/api/private-alpha/access',base_url='https://alpha.example.invalid',headers=headers).json,{'enabled':True})
        self.assertEqual(client.get('/private-alpha/api/private-alpha/status',base_url='https://alpha.example.invalid',headers=headers).status_code,200)
        self.assertEqual(client.get('/api/existing',headers=headers).json,{'service':'synthetic-production','unchanged':True})
        self.assertIsNone(database._connection_factory.get())
    def test_experimental_coaching_access_is_account_scoped(self):
        from coaching.private_alpha.http import create_preview
        from contextlib import closing
        from werkzeug.security import generate_password_hash
        alpha=create_preview(self.store.path,root=self.root,secret='synthetic-shared-secret-not-a-real-secret',native=True,enabled=True,require_https=True)
        client=SharedTests.client(self,alpha)
        import hashlib,time
        token='x'*43
        with closing(self.store.connect()) as con, con:
            con.execute('INSERT INTO users(id,username,name,lastname,email,password) VALUES (2,?,?,?,?,?)',
                ('other-test-user','Other','','','not-a-real-password-hash'))
            con.execute('UPDATE users SET password=? WHERE id=2',(generate_password_hash('synthetic-password-only'),))
            con.execute('INSERT INTO mobile_sessions(token_hash,user_id,expires_at) VALUES (?,?,?)',
                (hashlib.sha256(token.encode()).hexdigest(),2,int(time.time())+3600))
        denied=client.get('/private-alpha/api/private-alpha/access',base_url='https://alpha.example.invalid',headers={'Authorization':'Bearer '+token})
        self.assertEqual(denied.json,{'enabled':False})
    def test_kill_switch_reserves_namespace_and_preserves_legacy(self):
        client=SharedTests.client(self,None)
        self.assertEqual(client.get('/private-alpha/api/private-alpha/health').status_code,503)
        self.assertEqual(client.get('/api/existing').status_code,200)
    def test_preview_startup_failure_cannot_take_down_legacy_routes(self):
        from coaching.private_alpha.shared import create_app
        legacy=Flask('synthetic-startup')
        legacy.add_url_rule('/api/existing',view_func=lambda:{'unchanged':True})
        with patch.dict(sys.modules,{'backend.app':SimpleNamespace(app=legacy)}),patch.dict(os.environ,{'POCKETPT_PRIVATE_ALPHA_MOUNT':'1'}),patch('coaching.private_alpha.wsgi.create_app',side_effect=ValueError('synthetic-private-detail')):
            with self.assertLogs('coaching.private_alpha.shared',level='ERROR') as logs:client=Client(create_app(),Response)
        self.assertEqual(client.get('/api/existing').status_code,200)
        self.assertEqual(client.get('/private-alpha/api/private-alpha/health').status_code,503)
        self.assertNotIn('synthetic-private-detail',' '.join(logs.output))

if __name__=='__main__':
    stream=io.StringIO();t=time.perf_counter();r=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SharedTests))
    path=base.ROOT/'.training-evaluation/stage10_1'/(sys.argv[1]+'.json')
    path.write_text(json.dumps({'tests':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'seconds':time.perf_counter()-t,'output':stream.getvalue(),'paid_calls':0},indent=2),encoding='utf-8')
    print(stream.getvalue());raise SystemExit(0 if r.wasSuccessful() else 1)
