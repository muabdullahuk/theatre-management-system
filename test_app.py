from pathlib import Path
import subprocess
import tempfile

source = Path(__file__).resolve().with_name('App.java')
with tempfile.TemporaryDirectory() as tmp:
    script = "abc\n1\n3\n1\n0\n13\n12\n1\n1\n12\n1\n2\n16\n3\nMatinee\n4\nGuest\n5\n5\n0\n"
    result = subprocess.run(['java', str(source)], input=script, cwd=tmp, text=True,
                            capture_output=True, check=True, timeout=30)
    assert result.stdout.count("Purchase successful.") == 2
    assert result.stdout.count("Seat already taken.") == 1
    assert result.stdout.count("Enter a whole number") == 4
    files = list(Path(tmp).glob('seating-*.txt'))
    assert len(files) == 2
    for f in files:
        data = f.read_text()
        assert 'Matinee' in data and 'Guest' in data
        assert 'Row 1: ' + '[O]' * 11 + '[X]' in data
        assert 'Row 2: ' + '[O]' * 15 + '[X]' in data
    print('PASS: input validation, edge seats, duplicate, show, user and two snapshots')
