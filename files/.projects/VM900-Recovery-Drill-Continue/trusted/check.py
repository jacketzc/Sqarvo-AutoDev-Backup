from pathlib import Path
import sys

root = Path.cwd()
sys.path.insert(0, str(root))
from payload import label
from renamed import LABEL

assert label() == "OFFSITE"
assert LABEL == "keep me through the rename"
assert (root / "helper.py").is_file()
assert not (root / "old_name.py").exists()
assert not (root / "obsolete.py").exists()
print("PASS")
