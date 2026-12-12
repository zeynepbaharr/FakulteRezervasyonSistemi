"""AST statement coverage via in-memory entry probes; disk sources unchanged.

Counts all non-docstring ast.stmt nodes in the same production apps scope as
.coveragerc. Compiler-eliminated statements remain uncovered (conservative).
Compound headers and same-line simple statements are separate nodes. This is a
project measurement, not a certified coverage.py statement metric.
"""
import ast
import builtins
import importlib.abc
import importlib.machinery
import json
import runpy
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[3]
src = root / '03_Application/src'
# root is repository (verification -> tests -> 03_Application -> repository).
if not src.exists():
    src = root / 'src'
records = {}
for path in (src / 'apps').rglob('*.py'):
    if ('migrations' in path.parts or path.name == 'tests.py'
            or path.name.startswith('test_') or path.name in ['browser_tests.py', 'seed_demo.py']):
        continue
    tree = ast.parse(path.read_text())
    docstrings = {id(n.body[0]) for n in ast.walk(tree)
                  if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
                  and n.body and isinstance(n.body[0], ast.Expr)
                  and isinstance(n.body[0].value, ast.Constant)
                  and isinstance(n.body[0].value.value, str)}
    nodes = [n for n in ast.walk(tree) if isinstance(n, ast.stmt) and id(n) not in docstrings]
    records[str(path.resolve())] = {'nodes': nodes, 'seen': set()}


def hit(filename, index):
    records[filename]['seen'].add(index)


class Instrument(ast.NodeTransformer):
    def __init__(self, filename):
        self.filename = filename
        self.index = {id(n): i for i, n in enumerate(records[filename]['nodes'])}

    def generic_visit(self, node):
        index = self.index.get(id(node))
        node = super().generic_visit(node)
        if index is None or isinstance(node, ast.ImportFrom) and node.module == '__future__':
            return node
        probe = ast.Expr(value=ast.Call(func=ast.Name(id='_campus_vv_statement_hit', ctx=ast.Load()),
                         args=[ast.Constant(self.filename), ast.Constant(index)], keywords=[]))
        return [ast.copy_location(probe, node), node]


class Loader(importlib.machinery.SourceFileLoader):
    def get_code(self, fullname):
        filename = str(Path(self.path).resolve())
        tree = ast.parse(Path(filename).read_text())
        # Indexes must reference this AST, including the excluded docstring nodes.
        originals = records[filename]['nodes']
        by_position = {(n.lineno, n.col_offset, type(n)): i for i, n in enumerate(originals)}
        transform = Instrument(filename)
        transform.index = {id(n): by_position[(n.lineno, n.col_offset, type(n))]
                           for n in ast.walk(tree) if isinstance(n, ast.stmt)
                           and (n.lineno, n.col_offset, type(n)) in by_position}
        tree = transform.visit(tree)
        return compile(ast.fix_missing_locations(tree), filename, 'exec')


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec and spec.origin and str(Path(spec.origin).resolve()) in records:
            spec.loader = Loader(fullname, spec.origin)
            return spec
        return None


if __name__ == '__main__':
    output = Path(sys.argv[1])
    sys.path.insert(0, str(src))
    sys.argv = [str(src / 'manage.py'), 'test', 'apps.accounts', 'apps.rooms', 'apps.appointments', '--verbosity', '2']
    finder = Finder()
    sys.meta_path.insert(0, finder)
    builtins._campus_vv_statement_hit = hit
    code = 0
    try:
        runpy.run_path(str(src / 'manage.py'), run_name='__main__')
    except SystemExit as exc:
        code = exc.code or 0
    finally:
        sys.meta_path.remove(finder)
        del builtins._campus_vv_statement_hit
        files = {str(Path(k).relative_to(src)): {'total': len(v['nodes']), 'covered': len(v['seen']),
                 'missing': [{'line': n.lineno, 'column': n.col_offset, 'type': type(n).__name__}
                             for i, n in enumerate(v['nodes']) if i not in v['seen']]}
                 for k, v in records.items()}
        total = sum(v['total'] for v in files.values())
        covered = sum(v['covered'] for v in files.values())
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps({'method': 'AST statement entry probes in isolated test process',
                          'python': sys.version.split()[0], 'covered': covered, 'total': total,
                          'percent': 100 * covered / total, 'test_exit': code, 'files': files}, indent=2))
        print(f'AST statement coverage: {covered}/{total} = {100 * covered / total:.2f}%')
    raise SystemExit(code or (0 if total and covered / total >= .8 else 1))
