#!/usr/bin/env python3
"""Restore a module validation in an exported progress file, without fabricating scores."""
import argparse
import datetime
import json
from pathlib import Path


def restore(data, module_id, reason):
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError('reason required')
    if data.get('format') != 'learning-progress' or data.get('version') != 1:
        raise ValueError('exported learning-progress file required')
    module = data['state']['modules'][module_id]
    signature = module.get('active', {}).get('signature')
    if not isinstance(signature, str) or not signature:
        raise ValueError('open this module and export its progress first')
    module['restored'] = {'signature': signature, 'reason': reason.strip(),
                          'date': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--module', required=True)
    parser.add_argument('--reason', required=True)
    args = parser.parse_args()
    try:
        data = restore(json.loads(args.input.read_text()), args.module, args.reason)
        with args.output.open('x') as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, str(error) + '\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
