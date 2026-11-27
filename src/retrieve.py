"""Offline lexical evidence retrieval. No model-generated answer yet."""
import argparse
import json
import re
from pathlib import Path


def terms(text):
    return set(re.findall(r'[a-z0-9]+', text.lower()))


def retrieve(directory, query, top_k=3):
    if not query.strip() or top_k < 1:
        raise ValueError('Use a nonempty query and positive top_k')
    query_terms = terms(query)
    hits = []
    paths = sorted(Path(directory).glob('*.md'))
    if not paths:
        raise ValueError('Corpus must contain Markdown documents')
    for path in paths:
        for number, paragraph in enumerate(path.read_text(encoding='utf-8').split('\n\n'), 1):
            overlap = query_terms & terms(paragraph)
            if overlap:
                hits.append({'source': path.name, 'chunk': number, 'text': paragraph.strip(),
                             'score': len(overlap) / len(query_terms)})
    hits.sort(key=lambda hit: (-hit['score'], hit['source'], hit['chunk']))
    selected = hits[:top_k]
    return {'status': 'evidence_found' if selected else 'insufficient_evidence',
            'mode': 'lexical_retrieval_only', 'citations': selected}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('query')
    parser.add_argument('--top-k', type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(retrieve(args.directory, args.query, args.top_k), indent=2))


if __name__ == '__main__':
    main()
