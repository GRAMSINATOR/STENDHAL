"""Reproduce the narrow retrieval test. This is an offline audit fixture."""
import json, tempfile, shutil, sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here/'workshop/tools'))
import workshop

def run():
    opener = "Clara listened to Anna’s solo from the back row."
    detail = "Clara heard every note."
    question = "“How much of it could you hear from back there?” Anna asked afterwards."
    answer = "“Most of it.”"
    extra = "The concert was on a Thursday."
    examples = {
        'before': [opener, detail, question, answer],
        'after': [opener, question, answer, detail],
        'removed': [opener, question, answer],
        'day1': [opener, extra, detail, question, answer],
        'day2': [opener, detail, question, answer, extra],
    }
    with tempfile.TemporaryDirectory() as d:
        work = Path(d)/'clara'
        shutil.copytree(here/'workshop/works/clara',work)
        meta = workshop.paths(work)
        for name, lines in examples.items():
            assert name not in meta
            meta[name] = {'basis': [], 'source': 'temporary audit fixture'}
            (work/'texts'/(name+'.txt')).write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
        (work/'studio/versions.json').write_text(json.dumps(meta),encoding='utf-8')
        workshop.validate(work)
        cases = [('before','after'), ('before','removed'), ('day1','day2'), ('early12','late12')]
        print(json.dumps([workshop.compare(work,a,b) for a,b in cases], ensure_ascii=False,indent=2))

if __name__ == '__main__':
    run()
