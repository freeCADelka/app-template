from freecadelka_example.cli import main

def test_cli_success(capsys):
    assert main(["  КЖ   1 "]) == 0
    assert capsys.readouterr().out == "КЖ 1\n"

def test_cli_invalid(capsys):
    assert main([" "]) == 2
    output = capsys.readouterr()
    assert not output.out
    assert "Пустое" in output.err
