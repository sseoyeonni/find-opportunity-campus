import sys
import os
import json
import tempfile
import unittest
from pathlib import Path
from datetime import date
from unittest.mock import patch

BASE = Path(os.environ.get('PROJECT_UNDER_TEST', str(Path(__file__).resolve().parents[1]))).resolve()
sys.path.insert(0, str(BASE))
import pandas as pd
import recommender as r
import collect as c
from streamlit.testing.v1 import AppTest

TODAY = date(2026, 12, 11)
DATA = r.validate_dataset(pd.read_csv(BASE/'data/opportunities.csv', dtype={'id': str}))
CONDITIONS = dict(target='대학생', kinds=['공모전', '대외활동'], categories=['광고/마케팅'], keywords=['콘텐츠', 'sns'], min_days=7)

def item(**kw):
    row = dict(id='1', title='SNS 콘텐츠 공모전', kind='공모전', organizer='테스트', target_labels=['대학생'], categories=['광고/마케팅'], start_date='2026-12-01', end_date='2026-12-18', deadline_status='known', keyword_tokens=[], source_url='https://www.wevity.com/?gbn=view&ix=1', collected_at='2026-12-11T13:00:00+09:00')
    row.update(kw)
    return row

class LogicTests(unittest.TestCase):
    def test_real_data(self):
        self.assertEqual(len(DATA), 200)
        self.assertEqual(DATA.id.nunique(), 200)
        print('DATA', DATA.kind.value_counts().to_dict())
        print('DEFAULT_RESULTS', {k: len(v) for k,v in r.build_results(DATA, CONDITIONS, TODAY).items()})

    def test_all_user_combinations(self):
        for target in ['대학생','일반인','청소년']:
            for kinds in [['공모전'], ['대외활동'], ['공모전','대외활동']]:
                for days in [0,7,30]:
                    for fields, words in [([],[]), (['광고/마케팅'],[]), ([],['sns']), (['광고/마케팅'],['sns','콘텐츠'])]:
                        cond = dict(target=target,kinds=kinds,min_days=days,categories=fields,keywords=words)
                        out = r.build_results(DATA,cond,TODAY)
                        self.assertEqual(len(out['eligible']),len(out['recommended'])+len(out['no_interest_match']))
                        self.assertTrue(set(out['eligible'].id).isdisjoint(out['needs_review'].id))
                        for row in out['eligible'].to_dict('records'):
                            self.assertGreaterEqual(row['days_left'],days)
                            self.assertIn(row['kind'],kinds+['복합'])
                            self.assertTrue(target in row['target_labels'] or '제한없음' in row['target_labels'])

    def test_scoring(self):
        self.assertEqual(r.score_interest(item(), ['광고/마케팅'], ['sns','없는단어'])['score'],80)
        self.assertEqual(r.score_interest(item(), [], ['sns'])['score'],100)
        self.assertIsNone(r.score_interest(item(), [], [])['score'])

    def test_deadline_and_unknown(self):
        rows=[item(id='1'),item(id='2',end_date='2026-12-10'),item(id='3',start_date='2026-12-12'),item(id='4',end_date=None,deadline_status='ongoing'),item(id='5',target_labels=[])]
        out=r.build_results(pd.DataFrame(rows),CONDITIONS,TODAY)
        self.assertEqual(out['recommended'].id.tolist(),['1'])
        self.assertEqual(set(out['needs_review'].id),{'4','5'})

    def test_input_errors(self):
        self.assertEqual(r.normalize_keywords(' SNS, sns, 콘텐츠, '), ['sns','콘텐츠'])
        for text in ['a,b,c,d,e,f','a'*31]:
            with self.assertRaises(ValueError): r.normalize_keywords(text)
        with self.assertRaises(ValueError): r.build_results(DATA,{**CONDITIONS,'kinds':[]},TODAY)

    def test_csv_and_refresh_preservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'data.csv'
            c.save_data(DATA,path)
            again=r.validate_dataset(pd.read_csv(path,dtype={'id':str}))
            self.assertEqual(len(again),200)
            original=path.read_bytes()
            with patch.object(c,'collect_opportunities',return_value=DATA.iloc[:1]):
                with self.assertRaises(ValueError): c.refresh_data(path)
            self.assertEqual(path.read_bytes(),original)
            with patch.object(c,'collect_opportunities',side_effect=PermissionError('403')):
                with self.assertRaises(PermissionError): c.refresh_data(path)
            self.assertEqual(path.read_bytes(),original)
            with patch.object(c,'collect_opportunities',return_value=DATA):
                self.assertEqual(c.refresh_data(path),200)
        blob=r.export_csv(pd.DataFrame([item(title='=1+1')]))
        self.assertTrue(blob.startswith(b'\xef\xbb\xbf'))
        self.assertIn("'=1+1",blob.decode('utf-8-sig'))

    def test_ui_workflow(self):
        at=AppTest.from_file(str(BASE/'app.py'), default_timeout=45).run()
        self.assertEqual(len(at.exception),0,[e.message for e in at.exception])
        print('UI_WIDGETS', [(e.type,getattr(e,'label','')) for e in at.sidebar if e.type in ['selectbox','multiselect','text_input','button','slider']])
        print('UI_INITIAL', [e.value for e in at.subheader][:4])
        save=next(b for b in at.button if b.label=='♡ 관심 저장')
        save.click().run()
        self.assertEqual(len(at.exception),0)
        self.assertEqual(len(at.session_state['saved_ids']),1)
        next(b for b in at.button if b.key.startswith('saved_')).click().run()
        self.assertEqual(len(at.session_state['saved_ids']),0)
        at.text_input[0].set_value('없는키워드XYZ')
        at.multiselect[1].set_value([])
        next(b for b in at.button if b.label=='내 조건으로 추천받기').click().run()
        self.assertEqual(len(at.exception),0)
        self.assertEqual(len(at.session_state['results']['recommended']),0)
        at.text_input[0].set_value('')
        next(b for b in at.button if b.label=='내 조건으로 추천받기').click().run()
        self.assertEqual(len(at.exception),0)
        self.assertGreater(len(at.session_state['results']['recommended']),0)
        at.text_input[0].set_value('a,b,c,d,e,f')
        next(b for b in at.button if b.label=='내 조건으로 추천받기').click().run()
        self.assertEqual(len(at.exception),0)
        self.assertTrue(any('최대 5개' in e.value for e in at.error))
        at.text_input[0].set_value('sns')
        at.multiselect[0].set_value([])
        next(b for b in at.button if b.label=='내 조건으로 추천받기').click().run()
        self.assertEqual(len(at.exception),0)
        self.assertTrue(any('유형을 하나 이상' in e.value for e in at.error))
        print('UI_CHARTS',len(at.get('plotly_chart')),'DOWNLOADS',len(at.get('download_button')))

if __name__=='__main__':
    unittest.main(verbosity=2)
