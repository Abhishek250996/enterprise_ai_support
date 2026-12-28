import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "documents" / "refund_policy.txt"


def read_documents(file_path):

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print("Document Not Found", file_path)
        return file_path


def get_all_documents_file_path():
    folder = BASE_DIR / "data" / "documents"
    file_paths = []

    for file_name in sorted(os.listdir(folder)):

        file_path = os.path.join(folder, file_name)

        if os.path.isfile(file_path) and file_name.endswith(".txt"):
            file_paths.append(file_path)

    return file_paths


def process_multiple_documents():

    file_paths = get_all_documents_file_path()
    results = []

    for file_path in file_paths:
        file_content = read_documents(file_path)

        if file_content is None:
            continue

        cleaned_content = file_content.strip()
        results.append({"file_path": os.path.basename(file_path),
                        "content": cleaned_content,
                        "length": len(cleaned_content),
                        "status": "processed"})

    return results


if __name__ == "__main__":

    # content = read_documents(file_path)
    # print(content)

    # result = read_all_documents()
    # print(result)

    result = process_multiple_documents()
    print(result)
