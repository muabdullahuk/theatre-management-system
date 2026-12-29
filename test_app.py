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

    def run_session(commands):
        return subprocess.run(["java", str(source)], input=commands, text=True,
                              capture_output=True, cwd=tmp, check=True, timeout=30).stdout

    demo = run_session(source.with_name("demo.in").read_text())
    assert demo.count("Purchase successful.") == 1
    assert demo.count("Seat already taken.") == 1
    assert demo.count("[X]" + "\nRow 2: ") == 2
    partial = run_session("3\n  \n4\n\n1\n2\n")
    assert partial.count("Name required.") == 2
    assert partial.endswith("Session ended.\n")
    assert "Purchase successful." not in partial
    print("PASS: replay, blank names and incomplete booking")
