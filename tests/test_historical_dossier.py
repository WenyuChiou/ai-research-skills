"""Guard the bounded historical dossier and its synchronized Word exports."""
from hashlib import sha256
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def _markdown_text(text):
    lines = []
    for line in text.splitlines():
        if re.fullmatch(r'\s*(?:---+|```.*)\s*', line):
            continue
        if re.fullmatch(r'\s*\|[\s|:\-]+\|\s*', line):
            continue
        line = re.sub(r'^\s*(?:- |\d+\. )', '', line)
        line = re.sub(r'^#{1,6}\s+', '', line)
        lines.append(line.replace('|', ' ').replace('*', '').replace('`', ''))
    return ''.join(''.join(lines).split())


def _docx_text(path):
    with ZipFile(path) as archive:
        body = ET.fromstring(archive.read('word/document.xml'))
    return ''.join(element.text or '' for element in body.iter(W + 't'))


def test_original_yaml_evidence_and_verdicts_are_preserved():
    data = yaml.safe_load((DOCS / 'example-topic-dossier.gaps.yml').read_text())
    assert data['generated'] == '2026-05-22'
    assert data['recall']['unique_papers'] == 435
    assert data['recall']['screen']['retrieved'] == 25
    assert data['recall']['screen']['kept'] == 25
    assert [(g['id'], g['open'], g['verdict']) for g in data['gaps']] == [
        ('G1', 'occupied', 'no-go'), ('G2', 'open', 'conditional-go')]
    # Snapshot every pre-existing field; new interpretation cannot rewrite history.
    original_fields = {key: value for key, value in data.items()
                       if key not in {'record_status', 'interpretation_context'}}
    digest = sha256(json.dumps(original_fields, sort_keys=True,
                              ensure_ascii=False).encode()).hexdigest()
    assert digest == 'dbae4c36a2206bc367dedb965d2540bb354184b8cb684412e09b593113c86284'


def test_yaml_does_not_treat_history_as_current_selection():
    data = yaml.safe_load((DOCS / 'example-topic-dossier.gaps.yml').read_text())
    context = data['interpretation_context']
    assert data['record_status'] == 'historical-screening-example'
    assert context['historical_search_date'] == '2026-05-22'
    assert context['current_status'] == 'unknown'
    assert context['new_search_performed'] is False
    assert context['current_feasibility_verified'] is False
    assert context['researcher_selection']['status'] == 'not-recorded'
    assert context['researcher_selection']['selected_gap_id'] is None
    assert 'must explicitly select' in context['researcher_selection']['requirement']
    assert 'not proof of absence from the wider' in context['bounded_absence']
    assert 'do not mean that a gate passed' in context['neutral_scores'].replace('\n', ' ')


def test_bilingual_dossier_qualifications_and_original_scores():
    en = (DOCS / 'example-topic-dossier.md').read_text()
    tw = (DOCS / 'example-topic-dossier.zh-TW.md').read_text()
    for text in (en, tw):
        assert text.count('2026-05-22') >= 2
        assert '435' in text and '25' in text and '13' in text
        assert text.count('1/5') == 2
        assert text.count('3/5') == 7  # Six historical scores and one interpretation.
        assert 'conditional-go' in text
        for author in ('Kizilkaya', 'Sajja', 'Wang', 'Zhang', 'Ravindran',
                       'Batista', 'Schück', 'Braga', 'Khaki', 'Jiang'):
            assert author in text
    for required in (
        'contribution, and feasibility are therefore **unknown**',
        'No such selection is recorded here',
        'neutral scores do not pass gates or record researcher selection',
        'does not establish absence from the wider literature',
        'cannot\nguarantee complete recall',
    ):
        assert required in en
    for required in ('可行性均為**未知**', '此處未記錄這類選擇',
                     '中立分數不代表通過關卡或研究者已選定主題',
                     '不能證明更廣泛的文獻中不存在此類研究', '不能保證完整召回'):
        assert required in tw
    for removed in ('All three gates clear at neutral', 'No one has tried this',
                    'No paper builds calibrated', 'A full-recall search'):
        assert removed not in en
    for removed in ('三個關卡均以中立評價通過', '未曾有人嘗試過',
                    '尚無論文為社會水文學建立', '全召回檢索'):
        assert removed not in tw


def test_markdown_and_docx_have_complete_text_parity():
    for stem in ('example-topic-dossier', 'example-topic-dossier.zh-TW'):
        markdown = _markdown_text((DOCS / f'{stem}.md').read_text())
        docx = ''.join(_docx_text(DOCS / f'{stem}.docx').split())
        assert docx == markdown, f'{stem}: DOCX must mirror every source paragraph and table'


def test_dossier_appendix_lists_only_the_actual_catalog_files():
    expected = {f'example-topic-dossier.{suffix}' for suffix in
                ('md', 'docx', 'zh-TW.md', 'zh-TW.docx', 'bib', 'gaps.yml')}
    for name in expected:
        assert (DOCS / name).is_file(), name
    for suffix, heading, missing in (
        ('md', '## Appendix B.', 'comparison matrix is not included'),
        ('zh-TW.md', '## 附錄 B.', '未附逐篇文獻比較表'),
    ):
        source = (DOCS / f'example-topic-dossier.{suffix}').read_text(encoding='utf-8')
        appendix = source.split(heading, 1)[1]
        assert set(re.findall(r'`([^`]+\.(?:md|docx|bib|yml))`', appendix)) == expected
        assert 'docs/' in appendix and missing in appendix
        assert 'zh-TW/' not in appendix and 'en/' not in appendix


def test_dossier_bibliography_does_not_claim_an_excluded_work_is_cited():
    bib = (DOCS / 'example-topic-dossier.bib').read_text(encoding='utf-8')
    # The historical run retrieved Zeng, but neither dossier cites it.
    for suffix in ('md', 'zh-TW.md'):
        assert 'Zeng' not in (DOCS / f'example-topic-dossier.{suffix}').read_text(encoding='utf-8')
    comment, _, entries = bib.partition('@')
    assert 'Zeng' not in entries
    assert not re.search(r'Zeng[^@]+cited in the dossier', comment)
    # The file list now reports 13 records with DOIs. Check local identifiers,
    # without inferring that a resolver or the papers were consulted.
    identifiers = re.findall(r'^  doi\s*=\s*\{(10\.\d+/[^}]+)\}', entries, re.M)
    assert len(identifiers) == len(set(identifiers)) == 13


def test_dossier_author_names_match_the_doi_records():
    # Offline regression for the author fields corrected against Crossref.
    bib = (DOCS / 'example-topic-dossier.bib').read_text(encoding='utf-8')
    entries = {entry.split(',', 1)[0]: entry for entry in re.split(r'@\w+\{', bib)[1:]}
    for key, doi, expected in (
        ('khaki2025negotiator', '10.1080/10447318.2025.2495117',
         {0: 'Mouri Zadeh Khaki, Ahmad'}),
        ('ravindran2025conversational', '10.2166/wpt.2025.129', {5: 'Cwiertny, David'}),
        ('christenson2026groundwater', '10.1111/gwat.70067', {1: 'McCoy, Kurt'}),
        ('sajja2025bibliometric', '10.31223/x5sm61', {1: 'Xiong, Shirley'}),
        ('lei2025disaster', '10.18653/v1/2025.findings-acl.750',
         {2: 'Li, Weiyu', 4: 'Wang, Qi R.'}),
    ):
        assert '{' + doi + '}' in entries[key]
        authors = re.search(r'author\s*=\s*\{(.+)\}', entries[key]).group(1).split(' and ')
        for index, name in expected.items():
            assert authors[index] == name, key
    for suffix in ('md', 'zh-TW.md'):
        text = (DOCS / f'example-topic-dossier.{suffix}').read_text(encoding='utf-8')
        assert 'Mouri Zadeh Khaki et al. 2025' in text
