import ast

SRC = 'import hashlib\nh = hashlib.md5() \n'

def test_ast_finds_a_call():
    tree = ast.parse(SRC)
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call)]
    assert len(calls) == 1

def test_ast_resolves_the_dotted_name():
    tree = ast.parse(SRC)
    call = next(n for n in ast.walk(tree) if isinstance (n, ast.Call))
    assert isinstance(call.func, ast.Attribute)
    assert call.func.attr == 'md5'
    assert call.func.value.id == 'hashlib'

def test_package_importable():
    import quandon_cbom as m
    assert m.__version__