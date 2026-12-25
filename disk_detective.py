import argparse
import os

KB = 1024
MB = 1024 * 1024
GB = 1024 * 1024 * 1024


def format_size(size):
    """Turn a size in bytes into text with KB, MB or GB."""
    if size < MB:
        return f"{size / KB:.2f} KB"
    if size < GB:
        return f"{size / MB:.2f} MB"
    return f"{size / GB:.2f} GB"


def make_bar(percentage):
    """Make a bar where one block is 5%, with at least 1 block."""
    # Adding 0.5 before int() rounds to the nearest block, and a half goes up.
    return "█" * max(1, int(percentage / 5 + 0.5))


def is_skipped(folder, name):
    """Skip hidden items (like .DS_Store) and links."""
    return name.startswith(".") or os.path.islink(os.path.join(folder, name))


def scan_folder(path):
    """Collect the counts, file types and file sizes of a folder."""
    subdirectories = 0
    files_inside = 0
    types = {}
    type_sizes = {}  # total bytes for each file type
    files = []  # one (size, name, relative path) group for each file

    for folder, folder_names, file_names in os.walk(path):
        # Changing this list in place tells os.walk which folders to visit.
        folder_names[:] = [n for n in folder_names if not is_skipped(folder, n)]
        subdirectories += len(folder_names)

        for name in file_names:
            if is_skipped(folder, name):
                continue
            full_path = os.path.join(folder, name)
            size = os.path.getsize(full_path)
            # The relative path starts from the folder the user typed.
            files.append((size, name, os.path.relpath(full_path, path)))
            file_type = os.path.splitext(name)[1].lower() or "no extension"
            types[file_type] = types.get(file_type, 0) + 1
            type_sizes[file_type] = type_sizes.get(file_type, 0) + size
            if folder != path:
                files_inside += 1

    return {
        "subdirectories": subdirectories,
        "files_inside": files_inside,
        "types": types,
        "type_sizes": type_sizes,
        "files": files,
    }


def main(arguments=None):
    # None means: use the options typed in the terminal.
    parser = argparse.ArgumentParser(description="Print a report about a folder.")
    parser.add_argument(
        "--full-list", action="store_true", help="show all files, not only the top 5"
    )
    options = parser.parse_args(arguments)

    path = input("Directory path: ").strip()
    if not os.path.isdir(path):
        print("Wrong path")
        return

    result = scan_folder(path)
    files = result["files"]
    print(f"Subdirectories: {result['subdirectories']}")
    if not files:
        print("No files found")
        return

    types = sorted(result["types"].items())
    # The _ means: there is a third value (the path), but we do not use it here.
    biggest_size, biggest_name, _ = max(files)
    smallest_size, smallest_name, _ = min(files)
    print(f"Total files: {len(files)}")
    print(f"Files inside subdirectories: {result['files_inside']}")
    print("File types: " + ", ".join(f"{name} ({count})" for name, count in types))
    print(f"Biggest file: {biggest_name} ({format_size(biggest_size)})")
    print(f"Smallest file: {smallest_name} ({format_size(smallest_size)})")

    type_sizes = result["type_sizes"]
    # If all files are empty, use 1 so we do not divide by 0.
    total_size = sum(type_sizes.values()) or 1
    longest_name = max(len(name) for name in type_sizes)
    print("Total usage (biggest first):")
    # The minus puts big sizes first. Types with the same size go by name.
    for name, size in sorted(type_sizes.items(), key=lambda item: (-item[1], item[0])):
        percentage = size / total_size * 100
        print(f"{name:<{longest_name}}  {make_bar(percentage)} {percentage:.1f}%")

    biggest_first = sorted(files, reverse=True)
    if options.full_list:
        print("All files, biggest first:")
    else:
        print("Biggest files (top 5):")
        biggest_first = biggest_first[:5]
    for number, (size, _, relative_path) in enumerate(biggest_first, start=1):
        print(f"{number}. {relative_path} ({format_size(size)})")


if __name__ == "__main__":
    main()
