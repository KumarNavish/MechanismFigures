"""Repository checks: registry, generated files, links, install payload and one real render."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
CXX = os.environ.get('CXX') or shutil.which('g++') or shutil.which('clang++')


class Repo(unittest.TestCase):
    def test_registry_and_generated_files_are_current(self):
        r = subprocess.run([sys.executable, 'tools/build.py', '--check'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_atlas_keeps_its_3d_bias_and_its_history(self):
        data = json.loads((ROOT / 'assets/references.json').read_text())
        refs = data['references']
        self.assertGreaterEqual(sum(r['dim'] != 'flat' for r in refs) / len(refs), 0.75)
        self.assertNotEqual(refs[0]['dim'], 'flat')
        self.assertFalse({r['id'] for r in refs} & set(data['retired_ids']))
        for move in data['moves']:
            self.assertTrue(any(move in r['moves'] for r in refs), 'no reference teaches the move ' + move)

    def test_skill_entry_point(self):
        text = (ROOT / 'SKILL.md').read_text()
        self.assertTrue(text.startswith('---\nname: mechanism-figures\n'))
        self.assertLess(len(text.split()), 1000)
        description = re.search(r'^description: (.+)$', text, re.M)[1]
        self.assertLessEqual(len(description), 1024)
        self.assertIn((ROOT / 'VERSION').read_text().strip(), text)

    def test_local_links_resolve(self):
        for p in [ROOT / 'SKILL.md', ROOT / 'README.md', ROOT / 'AGENTS.md', *ROOT.glob('references/**/*.md'), *ROOT.glob('atlas/**/*.md'), *ROOT.glob('docs/*.md'), ROOT / 'llms.txt']:
            for target in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', p.read_text()):
                if not target.startswith(('http://', 'https://', 'mailto:')):
                    self.assertTrue((p.parent / target).exists(), f'{p.relative_to(ROOT)} -> {target}')

    def test_no_private_path_or_secret(self):
        for p in ROOT.rglob('*'):
            if p.is_file() and p.suffix in {'.md', '.json', '.py', '.mjs', '.yml', '.html', '.css', '.js'} and p.name != 'test_repo.py' and not {'.git', '.work', '.build', 'vendor'} & set(p.parts):
                self.assertIsNone(re.search(r'/Users/[A-Za-z0-9_]+/|sk-proj-|github_pat_', p.read_text()), str(p))

    def test_reference_lookup(self):
        out = subprocess.run([sys.executable, 'scripts/refs.py', 'cutaway'], cwd=ROOT, capture_output=True, text=True).stdout
        self.assertIn('kent-hopfion', out)
        self.assertTrue(all(Path(l.split('image: ')[1]).is_file() for l in out.splitlines() if 'image: ' in l))

    def test_installed_payload_is_the_working_skill(self):
        from install import install
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(install(Path(tmp))['path'])
            for name in ['SKILL.md', 'scripts/refs.py', 'kit/run.hpp', 'kit/mf.hpp', 'kit/mf.py', 'kit/API.md', 'kit/fonts/OFL.txt', 'examples/sheet.jpg', 'examples/pin-lock/scene.cpp', 'examples/where-it-rests/sim.cpp', 'atlas/change.jpg', 'atlas/landmarks.jpg', 'atlas/landmarks/panda.jpg', 'assets/references.json', 'references/atlas.md', 'THIRD_PARTY.md']:
                self.assertTrue((dest / name).is_file(), name)
            self.assertFalse((dest / 'tools').exists())
            self.assertFalse((dest / 'tests').exists())

    def test_examples_are_complete(self):
        for d in (p for p in (ROOT / 'examples').iterdir() if p.is_dir()):
            for name in ['figure.py', 'figure.png']:
                self.assertTrue((d / name).is_file(), f'{d.name}/{name}')

    @unittest.skipUnless(CXX, 'needs a C++20 compiler')
    def test_kit_draws_a_figure(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'scene.cpp').write_text('''#include "mf.hpp"
using namespace mf;
int main() {
  for (int k : {1, 2}) {
    Scene s(60, 45); s.frame_box({-1, -1, -1}, {2, 1, 1});
    int ball = s.add(sphere({0, 0, 0}, 1), {.color = BLUE}); s.cut(ball, {{{0, 0, 0}, {0.3f, -1, 0}}});
    s.add(extrude({{0, 0}, {1, 0}, {1, 1}, {0.5f, 0.2f}, {0, 1}}, -1, 0).move({1, -1, 0}), {.color = PEACH});
    s.add(arrow(std::vector<V>{{0, 0, 0}, {0, 0, 1.4f * k / 2}}, 0.04f), {.color = RED}); s.mark("centre", {0, 0, 0}); s.render(k == 1 ? "one" : "two");
  }
}
''')
            (Path(tmp) / 'figure.py').write_text(f'''import sys; sys.path.insert(0, {str(ROOT / 'kit')!r}); import mf
fig = mf.Figure(130, 60); a = fig.scene("scene.cpp", "one", 2, 10); b = fig.scene("scene.cpp", "two", 66, 10)
assert [round(x - a.x, 3) for x in a.at("centre")[:1]] == [round(x - b.x, 3) for x in b.at("centre")[:1]]
fig.title(3, 6, "a", "A cut ball"); a.label("centre", "centre", dx=0, dy=-20, leader=False); a.axis((-1, -1, -1), (1, -1, -1), ["0", "1"], "x")
fig.save()
''')
            r = subprocess.run([sys.executable, 'figure.py', '--draft'], cwd=tmp, capture_output=True, text=True, timeout=240)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            for name in ['figure.png', 'figure.pdf', 'figure-review.png']:
                self.assertGreater((Path(tmp) / name).stat().st_size, 5000, name)
            for args, out in ((['sketch', 'scene.cpp'], 'scene.png'), (['turn', 'scene.cpp', 'two'], 'two-turn.png')):
                r = subprocess.run([sys.executable, str(ROOT / 'kit/mf.py'), *args], cwd=tmp, capture_output=True, text=True, timeout=240)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertTrue((Path(tmp) / out).is_file())

    @unittest.skipUnless(CXX, 'needs a C++20 compiler')
    def test_kit_runs_a_system_and_draws_a_paper_figure(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'sim.cpp').write_text('''#include "run.hpp"
int main() {
  std::vector<double> z(2000), pair(2000);
  parallel(1000, [&](int i) { Rng a(i), b(i + 1); z[2 * i] = a.normal(); z[2 * i + 1] = b.normal(); pair[2 * i] = i / 1000.0; pair[2 * i + 1] = pair[2 * i] * pair[2 * i]; });
  save("noise", z, 2); save("runs", pair, 2);
}
''')
            (Path(tmp) / 'figure.py').write_text(f'''import sys; sys.path.insert(0, {str(ROOT / 'kit')!r}); import mf, numpy as np
d = mf.run("sim.cpp"); z = d["noise"]; assert z.shape == (1000, 2) and abs(np.corrcoef(z.T)[0, 1]) < 0.12 and abs(z.std() - 1) < 0.08
fig = mf.Paper(82, 50); a = fig.panel(12, 4, 60, 32, "knob", "outcome", "(a) One thousand runs", xlim=(0, 1), ylim=(0, 1.2))
x = np.linspace(0, 1, 50); a.plot(*d["runs"].T, ".", ms=2, color=mf.BLUE); mf.theory(a, x, x ** 2); mf.say(a, 0.3, 0.7, "theory"); fig.save()
''')
            r = subprocess.run([sys.executable, 'figure.py'], cwd=tmp, capture_output=True, text=True, timeout=240)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertGreater((Path(tmp) / 'figure.pdf').stat().st_size, 5000)


if __name__ == '__main__':
    unittest.main()
