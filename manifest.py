import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path


def file_size(num_bytes):
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB"]:  
        if size < 1024 or unit == "GB":
            return f"{size:.1f} {unit}"
        size = size / 1024


def file_info(path):
    p = Path(path)
    info = p.stat()
    modified = datetime.fromtimestamp(info.st_mtime)
    return {
        "file_name": p.name,
        "extension": p.suffix,
        "size_bytes": info.st_size,
        "size_readable": file_size(info.st_size),
        "modified_at": modified.strftime("%Y-%m-%d %H:%M:%S"),
    }


def columns(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        head = next(reader, None)
        if head is None:
            raise ValueError("File is empty")
    return head


def rows(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        next(reader, None)
        return sum(1 for row in reader if row)  


def data_type(value):
    value = value.strip()
    if value == "":
        return "empty"
    if value.lower() in ("true", "false"):  
        return "boolean"
    try:
        int(value)
        return "integer"
    except ValueError:
        pass
    try:
        float(value)
        return "float"
    except ValueError:
        pass
    try:
        datetime.strptime(value, "%Y-%m-%d") 
        return "date"
    except ValueError:
        pass
    return "string"  


def analyzer(path):
    name = columns(path)
    d_type = {col: Counter() for col in name}
    empty_s = {col: 0 for col in name}
    with open(path, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            for col in name:
                value = row.get(col) or ""
                kind = data_type(value)  
                if kind == "empty":
                    empty_s[col] += 1
                else:
                    d_type[col][kind] += 1
    result = []
    for col in name:
        count = d_type[col]
        if not count:
            col_type = "empty"
        elif set(count) == {"float", "integer"}:
            col_type = "float"
        else:
            col_type = count.most_common(1)[0][0]
        result.append({"name": col, "d_type": col_type, "empty": empty_s[col]})
    return result


def generate_manifest(csv_path, output_path="output/manifest.json"):
    manifest = file_info(csv_path)
    manifest["row_count"] = rows(csv_path)
    manifest["columns"] = analyzer(csv_path)
    manifest["column_count"] = len(manifest["columns"])
    manifest["generated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True) 
    with open(out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=4)
    return manifest


if __name__ == "__main__":
    result = generate_manifest("csv_data.csv", "output/manifest.json")
    print(json.dumps(result, indent=4))