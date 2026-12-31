from pathlib import Path
from tempfile import mkdtemp
import shutil
import filecmp

# Поклади скрипт поруч із відео й трьома кадрами. Запусти python pile.py.
base = Path(__file__).resolve().parent
root = Path(mkdtemp(prefix='shoot-', dir=base))
for card, names in {
    'A': ['frame132.png', 'frame314.png', 'work.mp4'],
    'B': ['frame805.png', 'frame314.png', 'work.mp4'],
    'C/друга карта': ['frame314.png', 'frame805.png']
}.items():
    folder = root / card
    folder.mkdir(parents=True)
    for i, name in enumerate(names):
        target = folder / ('take.MP4' if i == 2 else f'IMG_{i}.png')
        shutil.copyfile(base / name, target)
        assert filecmp.cmp(base / name, target, shallow=False)
(root / 'notes.txt').write_text('Залиш мене тут.', encoding='utf8')
(root / 'empty.mp4').touch()
print(root)
