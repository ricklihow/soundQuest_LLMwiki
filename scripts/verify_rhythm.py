"""Verify all rhythm lessons with the shared full-text, media and pagination audit."""
import sys
import verify_chord
if __name__=='__main__':
    if '--rhythm' not in sys.argv:sys.argv.append('--rhythm')
    verify_chord.main()
