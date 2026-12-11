from kps_ai_project import main


def test_main_prints_greeting(capsys):
    main()

    captured = capsys.readouterr()
    assert captured.out == "Hello from kps-ai-project!\n"
    assert captured.err == ""
