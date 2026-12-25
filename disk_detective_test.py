from disk_detective import GB, KB, MB, format_size, main, make_bar, scan_folder


def test_format_size_uses_the_right_unit():
    assert format_size(0) == "0.00 KB"
    assert format_size(3944) == "3.85 KB"
    assert format_size(521464) == "509.24 KB"
    assert format_size(MB - 1) == "1024.00 KB"
    assert format_size(MB) == "1.00 MB"
    assert format_size(GB - 1) == "1024.00 MB"
    assert format_size(GB) == "1.00 GB"


def test_make_bar_uses_one_block_for_5_percent():
    assert make_bar(100) == "█" * 20
    assert make_bar(64.3) == "█" * 13
    assert make_bar(25.3) == "█" * 5
    assert make_bar(12.5) == "█" * 3
    assert make_bar(9.2) == "█" * 2
    assert make_bar(0.5) == "█"
    assert make_bar(0) == "█"


def make_folder(tmp_path):
    """Build a small folder: 3 files on top, 1 in "sub", 1 in "sub/deep"."""
    deep = tmp_path / "sub" / "deep"
    deep.mkdir(parents=True)
    (tmp_path / "big.PDF").write_bytes(b"x" * 4096)
    (tmp_path / "notes.md").write_bytes(b"x" * 2048)
    (tmp_path / "README").write_bytes(b"x" * 2048)
    (tmp_path / "sub" / "code.py").write_bytes(b"x" * 1024)
    (deep / "other.py").write_bytes(b"x" * 2048)


def test_scan_folder_counts_all_levels(tmp_path):
    make_folder(tmp_path)
    result = scan_folder(str(tmp_path))
    assert result["subdirectories"] == 2
    assert len(result["files"]) == 5
    assert result["files_inside"] == 2
    assert result["types"] == {".pdf": 1, ".md": 1, "no extension": 1, ".py": 2}
    assert result["type_sizes"] == {
        ".pdf": 4096,
        ".md": 2048,
        "no extension": 2048,
        ".py": 3072,
    }
    assert max(result["files"]) == (4096, "big.PDF", "big.PDF")
    assert min(result["files"]) == (1024, "code.py", "sub/code.py")


def test_scan_folder_skips_hidden_items_and_links(tmp_path):
    (tmp_path / "a.txt").write_bytes(b"x")
    (tmp_path / ".DS_Store").write_bytes(b"x")
    (tmp_path / ".hidden").mkdir()
    (tmp_path / ".hidden" / "b.txt").write_bytes(b"x")
    (tmp_path / "broken_link").symlink_to(tmp_path / "missing")
    result = scan_folder(str(tmp_path))
    assert result["files"] == [(1, "a.txt", "a.txt")]
    assert result["subdirectories"] == 0


def run_main(monkeypatch, capsys, path, *options):
    """Run main() as if the user typed this path, and return the output."""
    monkeypatch.setattr("builtins.input", lambda prompt: str(path))
    main(list(options))
    return capsys.readouterr().out


def test_main_prints_the_report(tmp_path, monkeypatch, capsys):
    make_folder(tmp_path)
    assert run_main(monkeypatch, capsys, tmp_path) == (
        "Subdirectories: 2\n"
        "Total files: 5\n"
        "Files inside subdirectories: 2\n"
        "File types: .md (1), .pdf (1), .py (2), no extension (1)\n"
        "Biggest file: big.PDF (4.00 KB)\n"
        "Smallest file: code.py (1.00 KB)\n"
        "Total usage (biggest first):\n"
        ".pdf          ███████ 36.4%\n"
        ".py           █████ 27.3%\n"
        ".md           ████ 18.2%\n"
        "no extension  ████ 18.2%\n"
        "Biggest files (top 5):\n"
        "1. big.PDF (4.00 KB)\n"
        "2. sub/deep/other.py (2.00 KB)\n"
        "3. notes.md (2.00 KB)\n"
        "4. README (2.00 KB)\n"
        "5. sub/code.py (1.00 KB)\n"
    )


def get_usage(output):
    """Return only the "Total usage" lines of the report."""
    after_title = output.split("Total usage (biggest first):\n")[1]
    return after_title.split("Biggest files (top 5):\n")[0]


def test_main_total_usage_biggest_first(tmp_path, monkeypatch, capsys):
    (tmp_path / "Music.blend").write_bytes(b"x" * 521464)
    (tmp_path / "sphere.stl").write_bytes(b"x" * 205403)
    (tmp_path / "Liste 1.pdf").write_bytes(b"x" * 74850)
    (tmp_path / "shapes.py").write_bytes(b"x" * 5301)
    (tmp_path / "LEARNING.md").write_bytes(b"x" * 3944)
    assert get_usage(run_main(monkeypatch, capsys, tmp_path)) == (
        ".blend  █████████████ 64.3%\n"
        ".stl    █████ 25.3%\n"
        ".pdf    ██ 9.2%\n"
        ".py     █ 0.7%\n"
        ".md     █ 0.5%\n"
    )


def test_main_total_usage_with_only_empty_files(tmp_path, monkeypatch, capsys):
    (tmp_path / "a.txt").touch()
    (tmp_path / "b.md").touch()
    assert get_usage(run_main(monkeypatch, capsys, tmp_path)) == (
        ".md   █ 0.0%\n.txt  █ 0.0%\n"
    )


def make_six_files(tmp_path):
    """Make 6 files. The name order is different from the size order."""
    sizes = {"a": 3, "b": 6, "c": 1, "d": 5, "e": 2, "f": 4}
    for name, size in sizes.items():
        (tmp_path / f"{name}.txt").write_bytes(b"x" * size * KB)


def test_main_top_5_leaves_out_the_smallest(tmp_path, monkeypatch, capsys):
    make_six_files(tmp_path)
    output = run_main(monkeypatch, capsys, tmp_path)
    # Check only the new list: the old report also names the smallest file.
    assert output.split("Biggest files (top 5):\n")[1] == (
        "1. b.txt (6.00 KB)\n"
        "2. d.txt (5.00 KB)\n"
        "3. f.txt (4.00 KB)\n"
        "4. a.txt (3.00 KB)\n"
        "5. e.txt (2.00 KB)\n"
    )


def test_main_full_list_shows_all_files(tmp_path, monkeypatch, capsys):
    make_six_files(tmp_path)
    output = run_main(monkeypatch, capsys, tmp_path, "--full-list")
    assert output.split("All files, biggest first:\n")[1] == (
        "1. b.txt (6.00 KB)\n"
        "2. d.txt (5.00 KB)\n"
        "3. f.txt (4.00 KB)\n"
        "4. a.txt (3.00 KB)\n"
        "5. e.txt (2.00 KB)\n"
        "6. c.txt (1.00 KB)\n"
    )


def test_main_shows_where_files_with_the_same_name_are(tmp_path, monkeypatch, capsys):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    (tmp_path / "a" / "report.txt").write_bytes(b"x" * KB)
    (tmp_path / "b" / "report.txt").write_bytes(b"x" * 2 * KB)
    expected_list = "1. b/report.txt (2.00 KB)\n2. a/report.txt (1.00 KB)\n"

    output = run_main(monkeypatch, capsys, tmp_path)
    assert output.split("Biggest files (top 5):\n")[1] == expected_list
    # These two lines still show only the name.
    assert "Biggest file: report.txt (2.00 KB)\n" in output
    assert "Smallest file: report.txt (1.00 KB)\n" in output

    output = run_main(monkeypatch, capsys, tmp_path, "--full-list")
    assert output.split("All files, biggest first:\n")[1] == expected_list


def test_main_wrong_path(tmp_path, monkeypatch, capsys):
    assert run_main(monkeypatch, capsys, tmp_path / "missing") == "Wrong path\n"


def test_main_empty_folder(tmp_path, monkeypatch, capsys):
    output = run_main(monkeypatch, capsys, tmp_path)
    assert output == "Subdirectories: 0\nNo files found\n"
