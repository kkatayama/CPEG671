#!/usr/bin/env python3
"""Run on target A as a TA: inspect one student's CUPS container proof marker."""
import argparse
import re
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--token', required=True)
p.add_argument('--expect-absent', action='store_true')
a = p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{2,39}', a.token):
    p.error('Invalid token')
prefix = ['docker', 'compose', '-f', '/opt/cpeg-lab/target-host-a-extra/compose.yaml',
          'exec', '-T', 'cups']
path = '/tmp/cpeg-' + a.token + '.txt'
if a.expect_absent:
    r = subprocess.run(prefix + ['test', '!', '-e', path])
    if r.returncode:
        raise SystemExit('Could not verify marker absence. Check container health and issue a new token.')
    print('Confirmed absent before the attempt:', path)
else:
    raw = subprocess.check_output(prefix + ['cat', path], text=True)
    if 'CPEG_' + a.token not in raw or 'uid=' not in raw:
        raise SystemExit('Marker lacks expected token or command output')
    print('Observed container proof:', raw.strip())
    print('Record student, token, queue, job ID and observation time in the grading notes.')
